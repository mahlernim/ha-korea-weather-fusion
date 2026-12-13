"""Regression tests for short-lived reads and provider timestamps."""

from datetime import timedelta
from unittest.mock import patch

import pytest
from test_fusion import manager
from test_review_regressions import NOW, naver_html

from custom_components.weather_fusion.fusion import WeatherFusionEngine
from custom_components.weather_fusion.kma import parse_timed_fields
from custom_components.weather_fusion.naver import (
    parse_air_snapshot,
    parse_weather_snapshot,
)
from custom_components.weather_fusion.source import SourceSnapshot
from custom_components.weather_fusion.timestamps import provider_time


def test_kma_weather_and_air_expire_separately():
    html = """
    <div class="odam-updated"><a class="updated-at">
    <span>09.05.(토) 09:00</span></a></div>
    <span class="tmp">26</span>
    <div class="cmp-cur-weather-air">
    <p class="right">측정소 09.05.(토) 12:00 기준</p>
    <span class="air-lvv">7</span><span class="air-lvv">18</span></div>"""
    values, _, times = parse_timed_fields(html, NOW)
    data = SourceSnapshot("weather_go_kr", NOW, numeric=values, field_times=times)
    engine = WeatherFusionEngine({data.group: data}, NOW)
    assert engine.metric("temperature").value is None
    assert engine.metric("pm10").value == 18
    assert engine.metric("pm25").value == 7


def test_old_current_update_does_not_discard_dated_forecasts():
    html = (
        naver_html()
        + """
    <section class="_cs_weather"><div class="notice_area">
    <div class="layer_pop"><p class="desc">
    현재 및 1시간예보 09.05. 09:00 업데이트<br>
    시간별예보 09.05. 12:00 업데이트</p></div></div></section>"""
    )
    snapshot = parse_weather_snapshot(html, NOW)
    engine = WeatherFusionEngine({snapshot.group: snapshot}, NOW)
    assert engine.metric("temperature").value is None
    assert engine.metric("today_high").value == 32
    assert engine.forecast("forecast_3h").value == "비"


def test_air_concentrations_are_not_us_aqi_indices():
    html = """
    <div class="detail_content _today">
    <div class="survey_info"><li class="_fine_dust">
    <div class="figure_box _value">93</div></li></div>
    <div class="state_info"><div class="text_box">
    <span class="title">초미세</span><span class="num">15</span></div></div>
    <div class="state_info"><div class="text_box">
    <span class="title">미세</span><span class="num">16</span></div></div>
    <div class="offer_info">2026.09.05. 10:15 기준</div></div>"""
    snapshot = parse_air_snapshot(html, NOW)
    assert snapshot.numeric == {"pm10": 16, "pm25": 15}
    for seconds, expected in [(0, 15), (1, None)]:
        engine = WeatherFusionEngine(
            {snapshot.group: snapshot}, NOW + timedelta(seconds=seconds)
        )
        assert engine.metric("pm25").value == expected
    with pytest.raises(ValueError, match="no_values"):
        parse_air_snapshot(html.replace("state_info", "changed"), NOW)


def test_nearest_year_invalid_future_and_fallback():
    jan = NOW.replace(month=1, day=1)
    assert provider_time("12.31.(수) 23:50", jan).year == 2025
    assert provider_time("02.30. 02:00", NOW) is None
    snapshot = parse_weather_snapshot(naver_html(), NOW)
    engine = WeatherFusionEngine({snapshot.group: snapshot}, NOW)
    assert engine.metric("temperature").value == 31.8
    snapshot.field_times["temperature"] = NOW + timedelta(minutes=1)
    assert engine.metric("temperature").value is None


def test_batch_does_not_survive_notification_or_exception():
    m = manager()

    def read():
        m.health()
        m.status()
        m.forecast_health()
        m.metric("temperature")

    m._listeners.add(read)
    with patch.object(m, "_build_snapshots", wraps=m._build_snapshots) as build:
        m._notify()
        assert build.call_count == 1
        m._notify()
        assert build.call_count == 2
    with pytest.raises(RuntimeError), m.read_batch():
        raise RuntimeError
    assert m._read_engine is None
    m._kma_samples.clear()
    assert m.metric("temperature").value == 20


def test_history_is_local_and_warns_once_per_loss(caplog):
    m = manager()
    for ok in [False, True, False, False]:
        m._record_fields("naver_weather", NOW, {"humidity": ok})
    assert len(caplog.records) == 1
    item = m.field_history["naver_weather"]["humidity"]
    assert item == {"last_valid": NOW.isoformat(), "consecutive_misses": 2}
    m._record_fields("naver_weather", NOW, {"humidity": True})
    assert item["consecutive_misses"] == 0
    assert not manager().field_history


def test_implausible_clock_does_not_recover_without_refetch():
    snapshot = parse_weather_snapshot(naver_html(), NOW)
    later = NOW + timedelta(minutes=30)
    snapshot.field_times["temperature"] = later
    engine = WeatherFusionEngine({snapshot.group: snapshot}, later)
    assert engine.metric("temperature").value is None
    assert engine.metric("humidity").value == 50
    assert snapshot.field_attributes("humidity")["freshness_basis"] == "fetch_time"
    assert snapshot.field_attributes("temperature")["field_reported_at"] is None
