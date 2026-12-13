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
