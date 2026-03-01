import requests
import time

# Base URL (adjust if needed)
BASE_URL = "http://localhost:8001"

def test_project_xp():
    print("--- Testando XP de Projetos ---")
    # 1. Login/Register a test user
    test_user = {
        "email": f"test_xp_{int(time.time())}@example.com",
        "password": "password123"
    }
    
    reg_res = requests.post(f"{BASE_URL}/register", json=test_user)
    if reg_res.status_code != 200:
        print(f"Erro no registro: {reg_res.text}")
        return

    login_res = requests.post(f"{BASE_URL}/login", json=test_user)
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 2. Check initial XP
    me_res = requests.get(f"{BASE_URL}/me", headers=headers)
    initial_xp = me_res.json()["xp"]
    print(f"XP Inicial: {initial_xp}")

    # 3. Complete a project
    project_payload = {"project_id": "imc", "xp_reward": 50}
    comp_res = requests.post(f"{BASE_URL}/projects/complete", json=project_payload, headers=headers)
    print(f"Resposta Projeto: {comp_res.json()}")

    # 4. Verify XP increase
    me_res = requests.get(f"{BASE_URL}/me", headers=headers)
    final_xp = me_res.json()["xp"]
    print(f"XP Final: {final_xp}")
    
    if final_xp == initial_xp + 50:
        print("[OK] XP de Projeto creditado com sucesso!")
    else:
        print("[ERRO] Falha ao creditar XP de Projeto.")

def test_quiz_xp():
    print("\n--- Testando XP de Quizzes ---")
    # Use headers from previous test
    login_res = requests.post(f"{BASE_URL}/login", json={"email": "admin@pylearn.com", "password": "admin123"})
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 1. Get Quizzes
    quiz_res = requests.get(f"{BASE_URL}/quizzes", headers=headers)
    quizzes = quiz_res.json()
    if not quizzes:
        print("Nenhum quiz encontrado.")
        return
    
    quiz_id = quizzes[0]["id"]
    print(f"Testando Quiz ID: {quiz_id} ({quizzes[0]['title']})")

    # 2. Submit Correct Answers (Mocking knowledge of correct answers from seed)
    # Answers are index 1 and 1
    submit_payload = {"answers": [1, 1]}
    sub_res = requests.post(f"{BASE_URL}/quizzes/{quiz_id}/submit", json=submit_payload, headers=headers)
    print(f"Resposta Quiz: {sub_res.json()}")

    if sub_res.json().get("is_correct"):
        print("[OK] Quiz XP creditado com sucesso!")
    else:
        print("[ERRO] Falha no Quiz.")

if __name__ == "__main__":
    test_project_xp()
    test_quiz_xp()
