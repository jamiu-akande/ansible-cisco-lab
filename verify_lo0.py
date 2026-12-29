import sys
import requests

ROUTER_IP = "172.20.20.2"
URL = f"http://{ROUTER_IP}/jsonrpc"
AUTH = ("admin", "NokiaSrl1!")

payload = {
    "jsonrpc": "2.0",
    "id": 1,
    "method": "get",
    "params": {
        "commands": [
            {
                "path": "/interface[name=lo0]",
                "datastore": "state"
            }
        ]
    }
}

try:
    response = requests.post(URL, json=payload, auth=AUTH, timeout=10)
    response.raise_for_status()
    data = response.json()

    intf_state = data["result"][0]
    oper_state = intf_state.get("oper-state")
    description = intf_state.get("description", "No description")
    ip_list = intf_state["subinterface"][0]["ipv4"]["address"]
    ip_prefix = ip_list[0]["ip-prefix"]

    print(f"Router:      {ROUTER_IP}")
    print(f"Interface:   lo0 ({description})")
    print(f"IP Address:  {ip_prefix}")
    print(f"Oper State:  {oper_state.upper()}")

    if oper_state == "up" and ip_prefix == "10.255.255.1/32":
        print("\n[PASS] Verification successful: lo0 is UP with expected IP!")
        sys.exit(0)
    else:
        print("\n[FAIL] Interface state or IP did not match expected intent!")
        sys.exit(1)

except Exception as err:
    print(f"[ERROR] Could not verify router state: {err}")
    sys.exit(1)
