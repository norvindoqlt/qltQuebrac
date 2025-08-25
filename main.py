from fastapi import FastAPI, Query
from pydantic import BaseModel
import requests
import uvicorn

app = FastAPI()

# 🔧 Modelo de entrada
class CaptchaRequest(BaseModel):
    CLKey: str
    WEBURL: str
    WEBKey: str

class RetornoResult(BaseModel):
    CLKey: str
    IDTask: str

# 🚀 Endpoint que chama a API da 2Captcha
@app.post("/resolver-captcha")
def resolver_captcha(dados: CaptchaRequest):
    url = "https://api.2captcha.com/createTask"

    payload = {
        "clientKey": dados.CLKey,
        "task": {
            "type": "RecaptchaV2TaskProxyless",
            "websiteURL": dados.WEBURL,
            "websiteKey": dados.WEBKey
        }
    }

    resposta = requests.post(url, json=payload, verify=False)
    print("Payload enviado:", payload)
    print("Status da resposta:", resposta.status_code)
    print("Conteúdo da resposta:", resposta.text)
    if resposta.status_code == 200:
        return resposta.json()
    else:
        return {"erro": resposta.text, "status": resposta.status_code}
    
@app.get("/retornarSolucao")
def retornarSolucao(CLKey: str = Query(...), IDTask: str = Query(...)):
    url = f"https://2captcha.com/res.php?key={CLKey}&action=get&id={IDTask}"
    
    try:
        response = requests.get(url, verify=False)
        response.raise_for_status()
        return {"status": "sucesso", "resposta": response.text}
    except requests.exceptions.RequestException as e:
        return {"status": "erro", "detalhes": str(e)}
    

if __name__ == "__main__":
    uvicorn.run(app)