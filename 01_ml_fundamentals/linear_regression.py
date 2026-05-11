import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score


def run_linear_regression_demo():
    """
    선형 회귀 기초 데모.
    y = 2x + 1 + noise 형태의 데이터를 생성하고 모델을 학습합니다.
    """
    # 데이터 생성
    np.random.seed(42)
    X = np.random.rand(100, 1) * 10
    y = 2 * X.squeeze() + 1 + np.random.randn(100) * 2

    # 학습/테스트 분리
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # 모델 학습
    model = LinearRegression()
    model.fit(X_train, y_train)

    # 평가
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    print(f"Coefficient: {model.coef_[0]:.4f}  (expected ~2.0)")
    print(f"Intercept:   {model.intercept_:.4f}  (expected ~1.0)")
    print(f"MSE:         {mse:.4f}")
    print(f"R² Score:    {r2:.4f}")


if __name__ == "__main__":
    run_linear_regression_demo()
