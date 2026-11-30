# 스터디룸 이용 현황 · 출입 확인 (교내 동아리 해커톤 2024)

2024.08 교내 동아리 해커톤에서 만든 프로토타입입니다. 인하대 스터디룸은 예약만 하고 실제로 쓰지 않는 경우가 많았습니다. 그래서 예약 현황, 실제 이용 여부, 현장 출입 확인을 한곳에서 보려고 만들었습니다.

## 구성
| 경로 | 내용 |
|---|---|
| `tools/fetch_reservation_page.py` | 학교 포털의 시설 이용 조회 페이지 HTML 가져오기 |
| `tools/reservation_parser.py` | 포털에서 받은 시설예약 현황 CSV를 날짜별 예약 목록으로 정리 |
| `server/seat_status.py` | Flask-SocketIO로 좌석 사용 중 / 비어 있음 상태를 실시간으로 공유 (`templates/index.html`) |
| `server/pin_server.py` | 건물별 6자리 PIN 발급 · 5분마다 갱신 · 검증 API |
| `server/pin_client.py` | PIN 검증을 터미널에서 시험하는 클라이언트 |
| `server/lambda/` | 상태 API를 AWS Lambda에 올리는 serverless-wsgi 설정 |
| `web/pin-check/` | 현장에서 PIN을 입력하는 React 화면 |

## 실행
```bash
pip install flask flask-cors flask-socketio pandas requests beautifulsoup4
python server/pin_server.py        # http://127.0.0.1:5000
python server/seat_status.py
cd web/pin-check && npm install && npm start
```

예약 CSV에는 학생 이름과 학번이 들어 있어서 저장소에 넣지 않았습니다.
