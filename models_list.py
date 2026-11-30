import os
import requests

WORKSPACE_ID = "ws-pwgnyw0xmztp8mmg"
api_key = os.getenv("DASHSCOPE_API_KEY")
print("API Key 是否读到:", bool(api_key))

url = f"https://{WORKSPACE_ID}.cn-beijing.maas.aliyuncs.com/api/v1/models"
headers = {"Authorization": f"Bearer {api_key}"}
params = {"providers": "qwen", "capabilities": "TG", "page_no": 1, "page_size": 100}

session = requests.Session()
session.trust_env = False   # 忽略系统代理和环境变量中的代理设置

resp = session.get(url, headers=headers, params=params, timeout=30)
print("状态码:", resp.status_code)
data = resp.json()
if data.get("success"):
    print("符合条件的模型总数:", data["output"]["total"])
    for m in data["output"]["models"]:
        print(m["model"], "|", m["name"], "|", m["capabilities"])
else:
    print("调用失败:", data.get("code"), data.get("message"))

data = resp.json()
if data.get("success"):
    print("符合条件的模型总数:", data["output"]["total"])
    for m in data["output"]["models"]:
        print(m["model"], "|", m["name"], "|", m["capabilities"])
else:
    print("调用失败:", data.get("code"), data.get("message"))

