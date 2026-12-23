import requests
import time

JUDGE0_URL = "https://ce.judge0.com"

LANGUAGE_IDS = {
    "Python": 109
}

def execute_code(code, language, user_input=""):
    if language not in LANGUAGE_IDS:
        return {"error": "Language not supported yet."}

    payload = {
        "source_code": code,
        "language_id": LANGUAGE_IDS[language],
        "stdin": user_input,
        "cpu_time_limit": 2,
        "wall_time_limit": 5,
        "memory_limit": 128000
    }

    response = requests.post(
        f"{JUDGE0_URL}/submissions?base64_encoded=false&wait=false",
        json=payload,
        timeout=15
    )

    if response.status_code != 201:
        print("Judge0 Status:", response.status_code)
        print("Judge0 Response:", response.text)
        return {
            "output": "",
            "error": "Judge0 could not accept the submission. Check the terminal.",
            "status": "Submission Failed"
        }

    token = response.json()["token"]

    for _ in range(20):
        time.sleep(0.5)

        result_response = requests.get(
            f"{JUDGE0_URL}/submissions/{token}?base64_encoded=false",
            timeout=10
        )

        result_response.raise_for_status()
        result = result_response.json()
        status = result.get("status", {})

        if status.get("id") not in [1, 2]:
            return {
                "output": result.get("stdout") or "",
                "error": (
                    result.get("stderr")
                    or result.get("compile_output")
                    or result.get("message")
                    or ""
                ),
                "status": status.get("description", "Unknown")
            }

    return {
        "output": "",
        "error": "Execution timed out. Please try again.",
        "status": "Timeout"
    }