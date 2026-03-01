import requests

BASE_URL = "http://localhost:8090/api" # Through Unified Proxy Server

def debug_api():
    print("Tentando login admin...")
    login_res = requests.post(f"{BASE_URL}/login", json={"email": "admin@pylearn.com", "password": "admin123"})
    if login_res.status_code != 200:
        print(f"Erro no login: {login_res.status_code} - {login_res.text}")
        return
    
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    print("Tentando buscar /me...")
    me_res = requests.get(f"{BASE_URL}/me", headers=headers)
    print(f"Me: {me_res.status_code}")

    print("Tentando buscar /quizzes...")
    quiz_res = requests.get(f"{BASE_URL}/quizzes", headers=headers)
    print(f"Quizzes Status: {quiz_res.status_code}")
    if quiz_res.status_code != 200:
        print(f"Erro nos Quizzes: {quiz_res.text}")
    else:
        print(f"Sucesso! Encontrados {len(quiz_res.json())} quizzes.")

if __name__ == "__main__":
    debug_api()
