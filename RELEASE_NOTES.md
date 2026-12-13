# v0.9.1

## 한국어

네이버의 일부 지역에서 미세먼지와 초미세먼지 농도에 미국 대기질 지수가 표시되던 오류를 수정했습니다. 해당 센서를 자동화에 사용한다면 업데이트 후 값을 확인하세요.

- 기상청과 네이버의 현재 날씨 및 대기질은 항목별 제공 시각을 확인해 오래된 값을 제외합니다. 제공 시각을 확인할 수 없으면 조회 시각을 사용합니다.
- 진단 정보에 항목별 마지막 정상 처리 시각과 연속 누락 횟수를 추가하고, 한 번의 상태 갱신에서 반복 계산을 줄였습니다.

HACS에서 업데이트한 뒤 Home Assistant를 재시작하세요. 기존 설정은 그대로 유지됩니다.

## English

Fixed a problem where some Naver locations showed US AQI values as PM10 and PM2.5 concentrations. Check the readings after updating if you use these sensors in automations.

- Current weather and air quality readings from KMA and Naver now use field-specific provider times to exclude stale data. Fetch time is used when a provider time is unavailable.
- Diagnostics show each field’s last valid parse and consecutive misses. State updates perform fewer repeated calculations.

Update in HACS and restart Home Assistant. Existing settings are preserved.

# v0.9.0

## 한국어

집과 사무실 등 여러 위치를 각각 별도 기기와 날씨 엔티티로 추가할 수 있습니다.
기존 위치의 설정과 엔티티 ID는 유지됩니다.

- 위치 변경은 재구성 메뉴로 통일했습니다. 같은 위치의 사용자 설정을 유지하며 카탈로그 기본값으로 되돌리는 동작을 추가했습니다.
- 설정 중 진행 상태, 지역 선택 오류 복구, 기상청의 더 넓은 지역 선택 표시와 사용자 언어에 맞는 누락 항목을 개선했습니다.
- 잘못된 범위의 네이버 관측을 제외하고, 웨더아이 초기 연결이 통합 설정을 지연하지 않도록 수정했습니다.
- 자정 갱신 요청을 이어서 처리하고, 대기질 실패 재시도와 다시 로드할 때 진행 중인 작업 정리를 개선했습니다.

HACS에서 업데이트한 뒤 Home Assistant를 재시작하세요. 기존 구성 메뉴의 설정은 자동으로 이전됩니다. 통합을 삭제하거나 다시 만들 필요는 없습니다. 새 위치는 항목 추가로 설정하세요. 사용할 수 있는 소스가 전혀 없으면 설정을 저장할 수 없습니다.

기상청·네이버의 최신성은 가져온 시각을 기준으로 판단합니다. 시간별 예보는 네이버에서만 제공하며 모든 항목의 무중단 제공을 보장하지 않습니다. HACS 설치는 계속 사용자 지정 저장소 방식입니다.

## English

Add multiple locations, such as Home and Office, each with its own device and weather entity. Existing location settings and entity IDs are preserved.

- Location changes now use Reconfigure. Existing custom selectors are retained, with an explicit reset to current catalog defaults.
- Setup shows progress, offers recovery from location-selection errors, identifies broader KMA area selection and localizes missing-capability details.
- Invalid Naver observations are excluded. Initial Weatheri network requests no longer delay integration setup.
- Midnight refresh requests are coalesced, air-quality failures retry, and reload waits for owned tasks and cache writes to finish.

Update through HACS and restart Home Assistant. Existing Configure settings migrate automatically. Do not delete or recreate the integration. Use Add entry for another location. Saving still requires at least one usable source.

KMA/Naver freshness uses fetch time. Hourly forecasts remain Naver-only, and fallback cannot guarantee every capability. HACS installation still uses a custom repository.

# Korea Weather Fusion 0.8.0

## 한국어

Home Assistant 기본 날씨 카드에서 현재 날씨와 시간별·일별 예보를 볼 수 있습니다.
지역 설정은 시·도부터 단계별로 선택하고, 실제 조회 지역과 소스 검사 결과를
확인한 뒤 저장하도록 개선했습니다.

![기본 날씨 카드와 대기질·소스 상태](https://raw.githubusercontent.com/mahlernim/ha-korea-weather-fusion/v0.8.0/docs/images/overview-ko.png)

- **날씨 카드와 소스 상태:** 기본 `weather` 엔티티와 소스 상태 센서를 추가했습니다.
  기존 센서와 엔티티 ID는 유지합니다.
- **설정·재구성:** 대기 측정소를 바꿔도 날씨 지역을 유지합니다. 실패한 소스만
  다시 검사하고, 일부 데이터만 사용할 때는 제한 모드에 명시적으로 동의합니다.
  네이버 대기질은 선택 항목이므로 해당 카드가 없어도 나머지 정상 데이터를
  사용할 수 있습니다. Home Assistant의 서비스 통합 분류도 바로잡았습니다.
- **예보 정확성·복구:** 실제 한국 날짜와 시간을 유지해 오래된 ‘오늘/내일’ 예보가
  현재 값으로 선택되는 문제를 수정했습니다. 빈 표 셀·소수 기온·일부 오염물질
  누락 처리와 재시도·종료 시 정리를 개선했습니다.
- **문서:** 한국어 중심 안내와 영어 설명, 실제 설정 화면, 기본 카드 YAML 예시를
  포함했습니다. [설정 스크린샷과 사용법](https://github.com/mahlernim/ha-korea-weather-fusion/tree/v0.8.0#한국어)

**업데이트:** Home Assistant **2026.3.0 이상**이 필요합니다. HACS에서 업데이트를
다운로드한 뒤 Home Assistant를 다시 시작하세요. 통합을 삭제하거나 다시 만들
필요는 없습니다. 지역 변경은 통합 항목의 **재구성** 또는 **구성**에서 진행합니다.

일별 예보는 오늘·내일 최고/최저기온을 제공합니다. 시간별 온도가 없으면 해당
시간은 생략하며 확인할 수 없는 날씨 상태는 추정하지 않습니다.

## English

Use native Home Assistant weather cards for current weather and dated hourly/daily
forecasts. Guided setup now walks through province, forecast area and air station,
then reviews actual source locations and live checks before saving.

- Adds a native `weather` entity and source-status sensor while preserving existing
  sensors and entity IDs.
- Preserves the weather area when changing air stations, retries failed checks and
  requires explicit limited-mode acceptance when required data is missing. Naver
  air remains optional. Corrects the integration's Home Assistant service category.
- Retains actual Korean forecast dates and times so stale relative-day values do
  not override current forecasts. Improves empty-cell, decimal-temperature and
  partial-pollutant parsing, retry handling and shutdown cleanup.
- Includes Korean-first documentation, equivalent English guidance, real setup
  screenshots and a dashboard example using only built-in cards.

**Upgrade:** Requires Home Assistant **2026.3.0+**. Download the update in HACS and
restart Home Assistant. Do not recreate the integration; settings and entity IDs
remain. Use **Reconfigure** or **Configure** to change location.

Daily forecasts contain today's and tomorrow's high/low temperatures only. Hourly
entries without a temperature are omitted, and unknown conditions are not guessed.

**Validation / 검증:** 55 tests on each of Home Assistant 2026.3.0 and 2026.9.0,
Ruff, HACS validation and Hassfest. Screenshots show a real Seoul/Gangnam example
in Home Assistant 2026.9.0; provider readings vary over time.
