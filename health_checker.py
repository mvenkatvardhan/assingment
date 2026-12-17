
import requests
import subprocess
import urllib3

urllib3.disable_warnings()

url = "https://wisecow.local:8443"

print("====== WISECOW HEALTH CHECKER ======")

try:
    response = requests.get(url, verify=False, timeout=5)

    if response.status_code == 200:
        print("Application Status: HEALTHY")
    else:
        print("Application Status: UNHEALTHY")

except requests.RequestException:
    print("Application Status: UNHEALTHY")

try:
    result = subprocess.run(
        ["kubectl", "get", "pods", "-l", "app=wisecow", "-o", "jsonpath={.items[*].status.phase}"],
        capture_output=True,
        text=True,
        check=True
    )

    pod_status = result.stdout.strip()

    if pod_status and all(status == "Running" for status in pod_status.split()):
        print("Kubernetes Pod Status: HEALTHY")
    else:
        print("Kubernetes Pod Status: UNHEALTHY")

except subprocess.CalledProcessError:
    print("Kubernetes Pod Status: UNHEALTHY")

