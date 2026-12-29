import yaml

with open("network_intent.yml", "r") as file:
    data = yaml.safe_load(file)

print(f"=== Device Audit: {data['hostname']} ===")
print(f"Total Interfaces Defined: {len(data['interfaces'])}")

for intf in data["interfaces"]:
    print(f" - {intf['name']}: {intf['ip_address']} ({intf['description']})")
