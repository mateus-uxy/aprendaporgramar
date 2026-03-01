import requests
# Tenta fazer login, pega o token, atualiza a identidade e depois pede o cert
res = requests.post("http://localhost:8001/login", json={"email": "admin@pylearn.com", "password": "admin"})
if res.status_code == 200:
    token = res.json()["access_token"]
    print("Token obtido:", token[:10])
    
    # Check identity
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.put("http://localhost:8001/me/identity", json={"full_name": "Teste Silva", "cpf": "123.456.789-00"}, headers=headers)
    print("Identity Update:", r.status_code, r.text)
    
    # Request certificate for module 1
    r_cert = requests.post("http://localhost:8001/certificates/request/1", headers=headers)
    print("Request Cert:", r_cert.status_code, r_cert.text)
else:
    print("Login Failed:", res.text)
