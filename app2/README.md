# NASDAQ Top100 Rising Stocks - MVP (1-week)

## 목적
나스닥 시가총액 상위 종목 중 최근 5거래일 기준 상승한 종목들을 보여주는 간단한 웹 MVP.

## 개발 환경
- Python 3.11
- 패키지 관리자: uv (사용자 요청사항). 예시: `uv add <package>`
- 주요 라이브러리: FastAPI, Jinja2, pandas, yfinance, plotly

## 로컬 실행 (권장)
1. 프로젝트 루트에서 의존성 설치 (uv 사용 예시)
   ```bash
   uv add fastapi uvicorn[standard] jinja2 pandas yfinance plotly
   ```
2. 개발 서버 실행
   ```bash
   uv run app.main:app --reload
   ```
3. 브라우저 열기: http://localhost:8000

## Docker
빌드:
```bash
docker build -t nasdaq-mvp .
```
실행:
```bash
docker run -p 8000:8000 nasdaq-mvp
```

## 파일 구조
- app/main.py : FastAPI 엔트리포인트
- app/data.py : 데이터 수집 및 처리 로직 (yfinance 사용)
- app/templates/* : Jinja2 템플릿 (index.html, stock.html)
- nasdaq_top100.csv : 간단한 티커 목록 (MVP)
- requirements.txt, Dockerfile

## 확장 아이디어 (우선순위 낮음)
- 데이터 캐시, 스케줄러(Celery)
- 백테스트 도구, 사용자 맞춤 필터
- 실시간(혹은 15분 지연) 데이터 지원
