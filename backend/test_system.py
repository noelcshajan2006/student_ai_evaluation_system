import requests

# Base URL
BASE_URL = "http://127.0.0.1:8000"

# =========================
# ✅ TEST 1 — LOGIN SUCCESS
# =========================
def test_login_success():
    response = requests.post(
        f"{BASE_URL}/login",
        json={
            "username": "admin",
            "password": "1234"
        }
    )
    print("Login Success:", response.status_code, response.json())


# =========================
# ❌ TEST 2 — LOGIN FAIL
# =========================
def test_login_fail():
    response = requests.post(
        f"{BASE_URL}/login",
        json={
            "username": "admin",
            "password": "wrong"
        }
    )
    print("Login Fail:", response.status_code)


# =========================
# ✅ TEST 3 — EVALUATE SUCCESS
# =========================
def test_evaluate_success():
    response = requests.post(
        f"{BASE_URL}/evaluate?username=admin&password=1234",
        json={
            "content": "Artificial Intelligence is transforming industries and improving efficiency."
        }
    )
    print("Evaluate Success:", response.status_code, response.json())


# =========================
# ❌ TEST 4 — EVALUATE FAIL
# =========================
def test_evaluate_fail():
    response = requests.post(
        f"{BASE_URL}/evaluate?username=admin&password=wrong",
        json={
            "content": "Test content"
        }
    )
    print("Evaluate Fail:", response.status_code)


# =========================
# ▶ RUN ALL TESTS
# =========================
if __name__ == "__main__":
    print("Running Tests...\n")

    test_login_success()
    test_login_fail()
    test_evaluate_success()
    test_evaluate_fail()

    print("\nAll tests completed.")