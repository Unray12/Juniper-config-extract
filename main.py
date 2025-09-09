import json

with open("config.json", "r", encoding="utf-8") as f:
    data = json.load(f)

interfaces = []

def find_interfaces(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == "interface":
                extract_interface(v)
            else:
                find_interfaces(v)
    elif isinstance(obj, list):
        for item in obj:
            find_interfaces(item)

def extract_interface(value):
    if isinstance(value, list):
        for item in value:
            extract_interface(item)
    elif isinstance(value, dict):
        # Nếu có trường 'name' thì lấy
        if "name" in value and isinstance(value["name"], str):
            interfaces.append(value["name"])
        else:
            find_interfaces(value)  # Duyệt tiếp nếu không có 'name'
    elif isinstance(value, str):
        interfaces.append(value)

find_interfaces(data)

# Lọc None, loại trùng, giữ nguyên thứ tự
interfaces = [i for i in interfaces if i]
interfaces = list(dict.fromkeys(interfaces))

print("Danh sách interface tìm được:")
for iface in interfaces:
    print(iface)
