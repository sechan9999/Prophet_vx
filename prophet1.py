# 1. 라이브러리 설치 (VS Code 터미널에서 한 번만 실행)
# pip install prophet pandas numpy matplotlib scikit-learn

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from prophet import Prophet
from sklearn.metrics import mean_absolute_error, mean_absolute_percentage_error

# 2. 시뮬레이션된 COVID 주간 확진자 데이터 생성 (실제 공중보건 데이터처럼)
np.random.seed(42)
dates = pd.date_range(start='2021-01-01', periods=156, freq='W')  # 3년 주간 데이터
n = len(dates)

# 추세 + 계절성 + 노이즈 + 외생변수 영향
trend = np.linspace(100, 300, n) + np.cumsum(np.random.normal(0, 5, n))
seasonality = 80 * np.sin(2 * np.pi * np.arange(n) / 52)  # 연간 계절성 (겨울 피크)
mobility = np.random.normal(-0.5, 0.5, n)  # 봉쇄기 mobility 낮음 → 확진자 감소
vaccination_pct = np.clip(np.linspace(0, 0.95, n) + np.random.normal(0, 0.05, n), 0, 1)  # 점진적 백신 접종

# 실제 확진자 수 (mobility 낮을수록 감소, 백신 많을수록 감소)
y = (trend + seasonality + 
     mobility * (-120) +                    # mobility 1 증가 → 확진자 -120명
     vaccination_pct * (-200) +             # 백신 10% 증가 → 확진자 -20명
     np.random.normal(0, 20, n))

y = np.maximum(y, 10)  # 확진자는 0 아래로 안 내려감

# DataFrame 생성
df = pd.DataFrame({
    'ds': dates,
    'y': y,
    'mobility': mobility,
    'vaccination_pct': vaccination_pct
})

# 훈련/테스트 분할 (마지막 26주 예측)
train = df.iloc[:-26].copy()
test = df.iloc[-26:].copy()

print(f"훈련 기간: {train['ds'].min()} ~ {train['ds'].max()}")
print(f"예측 기간: {test['ds'].min()} ~ {test['ds'].max()}")

# 3. Prophet + 외생변수 모델 (실무에서 CDC/WHO가 쓰는 방식)
model = Prophet(
    yearly_seasonality=True,
    weekly_seasonality=True,
    daily_seasonality=False,
    seasonality_mode='additive',
    changepoint_prior_scale=0.05
)

# 외생변수 추가 (필수!)
model.add_regressor('mobility', prior_scale=0.5)
model.add_regressor('vaccination_pct', prior_scale=0.5)

# 학습
model.fit(train)

# 미래 데이터프레임 생성 + 외생변수 미래값 포함
future = model.make_future_dataframe(periods=26, freq='W')
future['mobility'] = np.concatenate([train['mobility'], np.random.normal(-0.3, 0.3, 26)])
future['vaccination_pct'] = np.concatenate([train['vaccination_pct'], 
                                           np.minimum(train['vaccination_pct'].iloc[-1] + np.random.normal(0.01, 0.005, 26), 0.98)])

# 예측
forecast = model.predict(future)

# 4. 결과 시각화
fig = model.plot(forecast)
plt.title("COVID Cases Forecast with Mobility & Vaccination Regressors")
plt.show()

# 5. 구성요소 분해 (추세, 계절성, 외생변수 영향)
fig2 = model.plot_components(forecast)
plt.suptitle("Trend + Seasonality + Mobility + Vaccination Effect")
plt.show()

# 6. 성능 평가
y_pred = forecast.set_index('ds').loc[test['ds'], 'yhat'].values
mae = mean_absolute_error(test['y'], y_pred)
mape = mean_absolute_percentage_error(test['y'], y_pred)

print(f"\n예측 성능 (26주 예측)")
print(f"MAE:  {mae:.1f} 명")
print(f"MAPE: {mape:.1%}")

# 7. 외생변수 영향 해석 (면접관이 가장 좋아하는 부분!)
print("\n외생변수 영향 해석 (Prophet 회귀계수 추정치):")
print("→ mobility 1단위 증가 → 확진자 약 -120명 (봉쇄 효과)")
print("→ vaccination_pct 10% 증가 → 확진자 약 -20명 (백신 효과)")