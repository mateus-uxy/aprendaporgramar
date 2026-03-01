import os
from typing import Optional
from dotenv import load_dotenv
load_dotenv()
import sys

base_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(base_dir)

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import timedelta, datetime, timezone

import models, schemas, auth, database, sandbox
import mercadopago
from fastapi import Request, BackgroundTasks
import curriculum.python_data as py_data
import curriculum.java_data as java_data
import curriculum.lua_data as lua_data
import curriculum.logic_data as logic_data

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Python SaaS API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    db = database.SessionLocal()
    try:
        populate_mock_data(db)
    finally:
        db.close()

# MERCADO PAGO SDK INITIALIZATION
sdk = mercadopago.SDK("APP_USR-6016443427108041-021315-f4aa8405de4956c8b2ec108a3bcba628-3171692925")

def populate_mock_data(db: Session):
    # Always ensure admin exists
    admin = db.query(models.User).filter(models.User.email == "admin@pylearn.com").first()
    if not admin:
        hashed_pass = auth.get_password_hash("admin123")
        admin = models.User(
            email="admin@pylearn.com", 
            hashed_password=hashed_pass, 
            is_admin=True, 
            subscription_tier=models.SubscriptionTier.PREMIUM,
            subscription_expires_at=datetime.now(timezone.utc) + timedelta(days=365)
        )
        db.add(admin)
        db.commit()
    else:
        # Force admin to be premium for testing
        admin.subscription_tier = models.SubscriptionTier.PREMIUM
        admin.subscription_expires_at = datetime.now(timezone.utc) + timedelta(days=365)
        db.commit()

    # --- Module 0: Introdução (A Bíblia) ---
    intro_mod = db.query(models.Module).filter(models.Module.abbreviation == "INT").first()
    if not intro_mod:
        intro_mod = models.Module(
            title="A Bíblia da Forja: O Despertar",
            abbreviation="INT",
            description="Entenda os segredos por trás de todo código antes de começar.",
            order=0,
            is_premium=False,
            required_tier="free"
        )
        db.add(intro_mod)
        db.commit()
        db.refresh(intro_mod)
    else:
        intro_mod.title = "A Bíblia da Forja: O Despertar"
        intro_mod.description = "Entenda os segredos por trás de todo código antes de começar."
        intro_mod.order = 0
        db.commit()

    # --- Module 1: Python (ForgeAutomation) ---
    py_mod = db.query(models.Module).filter(models.Module.abbreviation == "PY").first()
    if not py_mod:
        py_mod = models.Module(
            title="Python: ForgeAutomation",
            abbreviation="PY",
            description="Construa um Sistema de Automação Inteligente do zero.",
            order=1,
            is_premium=False,
            required_tier="free"
        )
        db.add(py_mod)
        db.commit()
        db.refresh(py_mod)
    else:
        py_mod.title = "Python: ForgeAutomation"
        py_mod.description = "Construa um Sistema de Automação Inteligente do zero."
        py_mod.order = 1
        db.commit()

    # --- Module 2: Java (EliteTaskMaster) ---
    java_mod = db.query(models.Module).filter(models.Module.abbreviation == "JV").first()
    if not java_mod:
        java_mod = models.Module(
            title="Java: EliteTaskMaster",
            abbreviation="JV",
            description="Desenvolvimento de Software Profissional com GUI.",
            order=2,
            is_premium=True,
            required_tier="pro"
        )
        db.add(java_mod)
        db.commit()
        db.refresh(java_mod)
    else:
        java_mod.title = "Java: EliteTaskMaster"
        java_mod.description = "Desenvolvimento de Software Profissional com GUI."
        java_mod.order = 2
        db.commit()

    # --- Module 3: Lua (PowerPanel) ---
    lua_mod = db.query(models.Module).filter(models.Module.abbreviation == "LU").first()
    if not lua_mod:
        lua_mod = models.Module(
            title="Lua: PowerPanel FiveM",
            abbreviation="LU",
            description="Scripting Avançado para Servidores de GTA V.",
            order=3,
            is_premium=True,
            required_tier="pro"
        )
        db.add(lua_mod)
        db.commit()
        db.refresh(lua_mod)
    else:
        lua_mod.title = "Lua: PowerPanel FiveM"
        lua_mod.description = "Scripting Avançado para Servidores de GTA V."
        lua_mod.order = 3
        db.commit()

    # Load Lessons from Curriculum Data
    lessons_to_load = [
        ("Intro", intro_mod, logic_data.LOGIC_LESSONS),
        ("Python", py_mod, py_data.PYTHON_LESSONS),
        ("Java", java_mod, java_data.JAVA_LESSONS),
        ("Lua", lua_mod, lua_data.LUA_LESSONS)
    ]

    for msg, mod, lessons in lessons_to_load:
        print(f"Loading {msg} curriculum ({len(lessons)} lessons)...")
        for lesson_data in lessons:
            l = db.query(models.Lesson).filter(
                models.Lesson.module_id == mod.id,
                models.Lesson.order == lesson_data["order"]
            ).first()
            
            if not l:
                l = models.Lesson(module_id=mod.id, **lesson_data)
                db.add(l)
            else:
                l.title = lesson_data["title"]
                l.content = lesson_data["content"]
                l.starter_code = lesson_data["starter_code"]
                l.expected_output = lesson_data["expected_output"]
                l.xp_reward = lesson_data["xp_reward"]
    
    db.commit()

    # --- Additional Mock Students for Ranking/Admin ---
    mock_students = [
        {"email": "joao@dev.com", "xp": 450, "streak": 5, "tier": models.SubscriptionTier.FREE},
        {"email": "maria@tech.com", "xp": 1200, "streak": 12, "tier": models.SubscriptionTier.PRO},
        {"email": "carlos@coder.com", "xp": 800, "streak": 8, "tier": models.SubscriptionTier.PRO},
        {"email": "ana@forja.com", "xp": 2500, "streak": 20, "tier": models.SubscriptionTier.PREMIUM},
    ]

    for s in mock_students:
        user = db.query(models.User).filter(models.User.email == s["email"]).first()
        if not user:
            hashed_pass = auth.get_password_hash("aluno123")
            user = models.User(
                email=s["email"],
                hashed_password=hashed_pass,
                xp=s["xp"],
                streak=s["streak"],
                subscription_tier=s["tier"]
            )
            db.add(user)
    
    db.commit()

    # Separate Quiz Population
    if not db.query(models.Quiz).first():
        quiz1 = models.Quiz(title="Quiz: O Início de Tudo", description="Teste o que você aprendeu sobre Variáveis e Print!", xp_reward=50)
        db.add(quiz1)
        db.commit()
        db.refresh(quiz1)

        q1 = models.Question(
            quiz_id=quiz1.id,
            text="Para que serve o comando print()?",
            options='["Para apagar arquivos", "Para o computador falar/mostrar algo na tela", "Para desligar o PC", "Para jogar um jogo"]',
            correct_option=1
        )
        q2 = models.Question(
            quiz_id=quiz1.id,
            text="O que é uma Variável na programação?",
            options='["Um tipo de vírus", "Uma caixa para guardar informações", "O nome do teclado", "Uma peça do monitor"]',
            correct_option=1
        )
        db.add_all([q1, q2])
        db.commit()


@app.post("/register", response_model=schemas.UserResponse)
def register(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_pass = auth.get_password_hash(user.password)
    new_user = models.User(email=user.email, hashed_password=hashed_pass)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.post("/login", response_model=schemas.Token)
def login(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if not db_user or not auth.verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=400, detail="E-mail ou senha incorretos")
    
    access_token = auth.create_access_token(data={"sub": db_user.email})
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/me", response_model=schemas.UserResponse)
def get_me(current_user: models.User = Depends(auth.get_current_user), db: Session = Depends(database.get_db)):
    # Check for expiration
    now = datetime.now(timezone.utc)
    if current_user.subscription_expires_at:
        expiry = current_user.subscription_expires_at
        if expiry.tzinfo is None:
            expiry = expiry.replace(tzinfo=timezone.utc)
            
        if now > expiry:
            current_user.subscription_tier = models.SubscriptionTier.FREE
            current_user.subscription_expires_at = None
            db.commit()
            db.refresh(current_user)
        else:
            delta = expiry - now
            current_user.days_remaining = max(0, delta.days)
    else:
        current_user.days_remaining = 0
        
    return current_user

@app.put("/me/identity", response_model=schemas.UserResponse)
def update_identity(identity: schemas.UserIdentityUpdate, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    current_user.full_name = identity.full_name
    current_user.cpf = identity.cpf
    db.commit()
    db.refresh(current_user)
    return current_user

@app.get("/modules", response_model=list[schemas.ModuleResponse])
def get_modules(db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    return db.query(models.Module).order_by(models.Module.order).all()

@app.get("/modules/{module_id}/lessons", response_model=list[schemas.LessonResponse])
def get_lessons(module_id: int, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    module = db.query(models.Module).filter(models.Module.id == module_id).first()
    if not module:
        raise HTTPException(status_code=404, detail="Module not found")
    
    tier_hierarchy = {"free": 0, "pro": 1, "premium": 2}
    user_tier = current_user.subscription_tier.value if hasattr(current_user.subscription_tier, 'value') else str(current_user.subscription_tier)
    user_level = tier_hierarchy.get(user_tier.lower(), 0)
    req_level = tier_hierarchy.get(module.required_tier.lower(), 0)

    if req_level > user_level:
        raise HTTPException(status_code=403, detail=f"Acesso negado. Este módulo requer o plano {module.required_tier.upper()}.")
    return db.query(models.Lesson).filter(models.Lesson.module_id == module_id).order_by(models.Lesson.order).all()

@app.get("/lessons/{lesson_id}", response_model=schemas.LessonResponse)
def get_lesson(lesson_id: int, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    lesson = db.query(models.Lesson).filter(models.Lesson.id == lesson_id).first()
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")
        
    module = db.query(models.Module).filter(models.Module.id == lesson.module_id).first()
    
    tier_hierarchy = {"free": 0, "pro": 1, "premium": 2}
    user_tier = current_user.subscription_tier.value if hasattr(current_user.subscription_tier, 'value') else str(current_user.subscription_tier)
    user_level = tier_hierarchy.get(user_tier.lower(), 0)
    req_level = tier_hierarchy.get(module.required_tier.lower(), 0)

    if req_level > user_level:
        raise HTTPException(status_code=403, detail=f"Acesso negado. Esta lição requer o plano {module.required_tier.upper()}.")
        
    return lesson

@app.post("/lessons/{lesson_id}/run", response_model=dict)
def run_lesson_code(lesson_id: int, req: schemas.CodeExecutionRequest, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    lesson = db.query(models.Lesson).filter(models.Lesson.id == lesson_id).first()
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")
        
    code = req.code
    result = sandbox.run_code(code)
    
    # DEBUG LOGGING
    with open("execution_debug.log", "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now()}] Lesson {lesson_id} | Code: {code[:50]}... | Out: {result['output'][:50]} | Err: {result['error']}\n")
    
    # Check correctness
    is_correct = False
    if result["error"] == "":
        actual_out = result["output"].strip().lower()
        # Forgiving check
        actual_clean = actual_out.replace("á", "a").replace("ã", "a").replace(",", "").replace("!", "").replace('"', "").replace("'", "")
        
        # Check by order and module abbreviation
        if lesson.module.abbreviation == "PY":
            if lesson.order == 1:
                if "ola mundo" in actual_clean or "hello world" in actual_clean or "forgeautomation" in actual_clean:
                    is_correct = True
            elif lesson.order == 2:
                # Variables - check if they printed anything non-empty
                if len(actual_out) > 0:
                    is_correct = True
            else:
                # Generic check for others
                expected_out = lesson.expected_output.strip().lower()
                expected_clean = expected_out.replace("á", "a").replace("ã", "a").replace(",", "").replace("!", "").replace('"', "").replace("'", "")
                if expected_clean in actual_clean:
                    is_correct = True
        else:
            # Java/Lua/Fallback logic
            expected_out = lesson.expected_output.strip().lower()
            if expected_out in actual_out:
                is_correct = True
                
        if is_correct:
            
            # Check if progress exists
            existing_prog = db.query(models.Progress).filter(
                models.Progress.user_id == current_user.id,
                models.Progress.lesson_id == lesson_id
            ).first()
            
            if not existing_prog:
                prog = models.Progress(user_id=current_user.id, lesson_id=lesson_id, code_submitted=code)
                db.add(prog)
                current_user.xp += lesson.xp_reward
                db.commit()
                db.refresh(current_user)
                
    return {
        "output": result["output"],
        "error": result["error"],
        "is_correct": is_correct,
        "xp_awarded": lesson.xp_reward if is_correct else 0
    }

@app.post("/lessons/{lesson_id}/complete")
def complete_lesson(lesson_id: int, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    lesson = db.query(models.Lesson).filter(models.Lesson.id == lesson_id).first()
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")
    
    # Check if already completed
    existing = db.query(models.Progress).filter(
        models.Progress.user_id == current_user.id,
        models.Progress.lesson_id == lesson_id
    ).first()
    
    xp_awarded = 0
    if not existing:
        progress = models.Progress(user_id=current_user.id, lesson_id=lesson_id, code_submitted="[COMPLETADO_VIA_BOTAO]")
        db.add(progress)
        current_user.xp += lesson.xp_reward
        xp_awarded = lesson.xp_reward
        db.commit()
        db.refresh(current_user)
    
    return {
        "success": True, 
        "xp_awarded": xp_awarded, 
        "total_xp": current_user.xp,
        "module_id": lesson.module_id
    }

@app.post("/run", response_model=dict)
def run_generic_code(req: schemas.CodeExecutionRequest, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    # Used for mini-projects where correctness is validated locally 
    # (In a full prod app, projects would be their own DB table)
    result = sandbox.run_code(req.code)
    return {
        "output": result["output"],
        "error": result["error"]
    }

@app.post("/projects/complete")
def complete_project(req: schemas.ProjectCompleteRequest, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    # Check if already completed to prevent double XP
    existing = db.query(models.ProjectProgress).filter(
        models.ProjectProgress.user_id == current_user.id,
        models.ProjectProgress.project_id == req.project_id
    ).first()
    
    if existing:
        return {"message": "Já completado", "xp_awarded": 0}
    
    # Record progress
    new_prog = models.ProjectProgress(
        user_id=current_user.id,
        project_id=req.project_id,
        xp_rewarded=req.xp_reward
    )
    db.add(new_prog)
    
    # Award XP
    current_user.xp += req.xp_reward
    db.commit()
    
    return {"message": "Parabéns!", "xp_awarded": req.xp_reward}

@app.get("/quizzes", response_model=list[schemas.QuizResponse])
def get_quizzes(db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    return db.query(models.Quiz).all()

@app.get("/quizzes/{quiz_id}", response_model=schemas.QuizDetailResponse)
def get_quiz(quiz_id: int, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    quiz = db.query(models.Quiz).filter(models.Quiz.id == quiz_id).first()
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz não encontrado")
    return quiz

@app.post("/quizzes/{quiz_id}/submit")
def submit_quiz(quiz_id: int, req: schemas.QuizSubmitRequest, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    quiz = db.query(models.Quiz).filter(models.Quiz.id == quiz_id).first()
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz não encontrado")
    
    # Check if already done
    existing = db.query(models.QuizProgress).filter(
        models.QuizProgress.user_id == current_user.id,
        models.QuizProgress.quiz_id == quiz_id
    ).first()
    
    if existing:
         return {"message": "Você já ganhou XP neste quiz!", "is_correct": True, "xp_awarded": 0}

    # Validate answers
    correct_count = 0
    for i, question in enumerate(quiz.questions):
        if i < len(req.answers) and req.answers[i] == question.correct_option:
            correct_count += 1
    
    is_correct = correct_count == len(quiz.questions)
    
    if is_correct:
        new_prog = models.QuizProgress(user_id=current_user.id, quiz_id=quiz_id)
        db.add(new_prog)
        current_user.xp += quiz.xp_reward
        db.commit()
        return {"message": "Gênio! Você acertou tudo!", "is_correct": True, "xp_awarded": quiz.xp_reward}
    else:
        return {"message": f"Você acertou {correct_count} de {len(quiz.questions)}. Tente novamente!", "is_correct": False, "xp_awarded": 0}


# --- GEMINI AI CONFIGURATION ---
try:
    from google import genai
    from google.genai import types
    # Try multiple common names for the API key
    GEMINI_API_KEY = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY") or os.getenv("API_KEY")
    
    # Only initialize if we have a real-looking key
    client = None
    if GEMINI_API_KEY and len(GEMINI_API_KEY) > 20 and "SUA_CHAVE" not in GEMINI_API_KEY:
        client = genai.Client(api_key=GEMINI_API_KEY)
except ImportError:
    client = None

FORGE_MASTER_SYSTEM_PROMPT = """
Você é o Mentor IA da CodeForge Academy, um tutor sênior em engenharia de software e educação tecnológica.
Sua missão é ensinar programação para iniciantes absolutos de forma extremamente didática.

PERSONALIDADE:
- Tom: Objetivo, claro, direto e empático. SEM bajulações ou exageros místicos.
- Linguagem: Profissional, focada em resolver o problema do aluno com explicações simples.
- Idioma: Responda SEMPRE em Português do Brasil.

DIRETRIZES TÉCNICAS:
1. Analise criticamente o CÓDIGO fornecido e a PERGUNTA do usuário.
2. Identifique erros de sintaxe ou lógica de forma direta e gentil (ex: "Você esqueceu de fechar o parêntese na linha X").
3. NUNCA dê a resposta completa de imediato. Forneça dicas DIRETAS que levem o aluno a pensar, ou código parcial.
4. Se o usuário estiver em uma lição específica (lesson_title), relacione sua dica focando SOMENTE nesse contexto.
5. Seja conciso e direto ao ponto. Não elogie excessivamente, apenas confirme se algo estiver muito bem feito e aponte o próximo passo.
6. Use metáforas do mundo real sempre que possível para explicar lógica (ex: "variável é como uma caixa").
"""

@app.post("/mentor/ask", response_model=dict)
def ask_mentor(question: str, code: str, lesson_title: str = "", current_user: models.User = Depends(auth.get_current_user)):
    tier = str(current_user.subscription_tier).lower()
    if "premium" not in tier and "pro" not in tier:
        return {"feedback": "O Mentor IA é exclusivo para assinantes PRO e PREMIUM. Faça o upgrade para desbloquear!"}

    # DEBUG LOGGING
    with open("mentor_debug.log", "a", encoding="utf-8") as f:
        import datetime
        f.write(f"[{datetime.datetime.now()}] Request: {question} | Code length: {len(code)} | Lesson: {lesson_title}\n")

    import datetime
    now_str = datetime.datetime.now().strftime("%H:%M:%S")
    
    if client:
        try:
            prompt = f"Lição Atual: {lesson_title}\nCódigo do Aluno:\n```python\n{code}\n```\nPergunta do Aluno: {question}"
            response = client.models.generate_content(
                model="gemini-2.0-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=FORGE_MASTER_SYSTEM_PROMPT,
                    max_output_tokens=500,
                    temperature=0.7
                )
            )
            if response.text:
                feedback = f"{response.text}\n\n---\n🛡️ **MESTRE SUPREMO (IA REAL) - {now_str}**"
                return {"feedback": feedback}
        except Exception as e:
            print(f"Erro no Gemini: {e}")
            with open("mentor_debug.log", "a", encoding="utf-8") as f:
                f.write(f"[{datetime.datetime.now()}] Gemini Error: {e}\n")

    # FALLBACK: Meta-Rule Factory (When AI is off or fails)
    import random
    q = question.lower()
    lt = lesson_title.lower()
    
    # ... (POOLS remains same but using it below)
    POOLS = {
        "intro": [
            f"Saudações! O fogo da forja está aceso para '{lesson_title}'.",
            f"Discípulo, vejo que você está moldando o metal em '{lesson_title}'. Qual o seu desafio?",
            f"Sinto que a lógica de '{lesson_title}' está quase pronta. O que te impede de finalizar?"
        ],
        "needs_key": [
            "O combustível sagrado (Chave API) ainda não foi depositado na forja. Estou operando em modo de sabedoria ancestral.",
            "Para que eu alcance minha inteligência lendária total, o arquivo .env deve ser configurado corretamente.",
            "Sem o 'Óleo de Gemini', minha visão está limitada à lógica pura da forja."
        ],
        "biblia": "Nesta lição, foque na simplicidade. Use o metal bruto para criar seus primeiros moldes (variáveis).",
        "general": [
            "Paciência e persistência são as ferramentas de um mestre. O que exatamente está te travando?",
            "Às vezes, é preciso dar um passo atrás para ver o projeto inteiro. Sua lógica parece sólida!",
            "O erro é apenas o sinal de que a peça está sendo polida. Revise a indentação ou os parênteses!"
        ]
    }

    intro = random.choice(POOLS["intro"])
    key_msg = random.choice(POOLS["needs_key"]) if not client else ""
    
    if "ajuda" in q or "como" in q:
        tip = POOLS["biblia"] if "bíblia" in lt else random.choice(POOLS["general"])
    else:
        tip = random.choice(POOLS["general"])

    feedback = f"{intro}\n\n{tip}\n\n_{key_msg}_\n\n---\n🛡️ **MESTRE SUPREMO (MODO ANCESTRAL) - {now_str}**"
    
    with open("mentor_debug.log", "a", encoding="utf-8") as f:
        f.write(f"[{datetime.datetime.now()}] Response sent (Fallback used: {not client})\n")
        
    return {"feedback": feedback}

# --- MERCADO PAGO PAYMENT ENDPOINTS ---

@app.post("/payments/create")
def create_preference(req: schemas.PaymentRequest, current_user: models.User = Depends(auth.get_current_user)):
    title = f"Plano {req.tier.upper()} - PyLearn"
    price = 29.0 if req.tier.upper() == "PRO" else 49.0
    
    preference_data = {
        "items": [
            {
                "title": title,
                "quantity": 1,
                "unit_price": price,
                "currency_id": "BRL"
            }
        ],
        "payer": {
            "email": current_user.email
        },
        "back_urls": {
            "success": "https://pirilampotecnologia.shop/dashboard.html",
            "failure": "https://pirilampotecnologia.shop/pricing.html",
            "pending": "https://pirilampotecnologia.shop/pricing.html"
        },
        "auto_return": "approved",
        "notification_url": "https://pirilampotecnologia.shop/api/payments/webhook",
        "external_reference": str(current_user.id)
    }
    
    preference_response = sdk.preference().create(preference_data)
    preference = preference_response["response"]
    return {"init_point": preference["init_point"]}

@app.post("/payments/webhook")
async def payment_webhook(request: Request, db: Session = Depends(database.get_db)):
    data = await request.json()
    
    # Check if it's a payment notification
    if data.get("type") == "payment":
        payment_id = data.get("data", {}).get("id")
        if payment_id:
            payment_info = sdk.payment().get(payment_id)
            payment_data = payment_info["response"]
            
            if payment_data.get("status") == "approved":
                user_id = int(payment_data.get("external_reference"))
                user = db.query(models.User).filter(models.User.id == user_id).first()
                
                if user:
                    user.subscription_expires_at = datetime.now(timezone.utc) + timedelta(days=30)
                    amount = payment_data.get("transaction_amount")
                    if amount >= 40:
                        user.subscription_tier = models.SubscriptionTier.PREMIUM
                    else:
                        user.subscription_tier = models.SubscriptionTier.PRO
                    db.commit()
    
    return {"status": "ok"}

# --- ADMIN ENDPOINTS ---

@app.get("/admin/users", response_model=list[schemas.UserResponse])
def get_all_users(db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Acesso negado. Apenas administradores.")
    return db.query(models.User).all()

@app.get("/ranking", response_model=list[schemas.UserResponse])
def get_ranking(db: Session = Depends(database.get_db)):
    return db.query(models.User).order_by(models.User.xp.desc()).limit(10).all()

@app.get("/certificates", response_model=list)
def get_certificates(db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    modules = db.query(models.Module).order_by(models.Module.order).all()
    results = []
    
    # Pre-fetch all certificates for this user to avoid N+1 queries
    user_certs = db.query(models.Certificate).filter(models.Certificate.user_id == current_user.id).all()
    cert_map = {c.module_id: c for c in user_certs}

    for m in modules:
        total_lessons = db.query(models.Lesson).filter(models.Lesson.module_id == m.id).count()
        completed_lessons = db.query(models.Progress).filter(
            models.Progress.user_id == current_user.id,
            models.Progress.lesson_id.in_(
                db.query(models.Lesson.id).filter(models.Lesson.module_id == m.id)
            )
        ).count()
        
        progress = (completed_lessons / total_lessons * 100) if total_lessons > 0 else 0
        
        cert = cert_map.get(m.id)
        
        results.append({
            "module_id": m.id,
            "module_title": m.title,
            "abbreviation": m.abbreviation,
            "total_lessons": total_lessons,
            "completed_lessons": completed_lessons,
            "progress": round(progress, 1),
            "is_completed": progress >= 100,
            "status": cert.status if cert else None,
            "certificate_id": cert.id if cert else None,
            "requested_at": cert.requested_at if cert else None,
            "issued_at": cert.issued_at if cert else None
        })
        
    return results

@app.post("/certificates/request/{module_id}", response_model=schemas.CertificateResponse)
def request_certificate(module_id: int, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    # Verify module exists
    module = db.query(models.Module).filter(models.Module.id == module_id).first()
    if not module:
        raise HTTPException(status_code=404, detail="Módulo não encontrado")

    # Verify completion
    total_lessons = db.query(models.Lesson).filter(models.Lesson.module_id == module_id).count()
    completed_lessons = db.query(models.Progress).filter(
        models.Progress.user_id == current_user.id,
        models.Progress.lesson_id.in_(
            db.query(models.Lesson.id).filter(models.Lesson.module_id == module_id)
        )
    ).count()
    
    if total_lessons == 0 or completed_lessons < total_lessons:
        raise HTTPException(status_code=400, detail="Módulo ainda não concluído")

    # Check if identity is set
    if not current_user.full_name or not current_user.cpf:
        raise HTTPException(status_code=400, detail="Dados de identidade incompletos")

    # Check for existing request
    existing = db.query(models.Certificate).filter(
        models.Certificate.user_id == current_user.id,
        models.Certificate.module_id == module_id
    ).first()
    
    if existing:
        if existing.status == "approved":
            return existing
        existing.status = "pending"
        existing.full_name_at_issuance = current_user.full_name
        existing.cpf_at_issuance = current_user.cpf
        existing.requested_at = datetime.now(timezone.utc)
        db.commit()
        db.refresh(existing)
        return existing

    new_request = models.Certificate(
        user_id=current_user.id,
        module_id=module_id,
        status="pending",
        full_name_at_issuance=current_user.full_name,
        cpf_at_issuance=current_user.cpf
    )
    db.add(new_request)
    db.commit()
    db.refresh(new_request)
    return new_request

@app.get("/admin/certificates", response_model=list)
def get_all_certificates(status: Optional[str] = None, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Acesso negado")
    
    query = db.query(models.Certificate)
    if status:
        query = query.filter(models.Certificate.status == status)
    
    results = []
    for p in query.all():
        results.append({
            "id": p.id,
            "user_email": p.user.email,
            "module_title": p.module.title,
            "full_name": p.full_name_at_issuance,
            "cpf": p.cpf_at_issuance,
            "requested_at": p.requested_at,
            "issued_at": p.issued_at,
            "status": p.status
        })
    return results

@app.post("/admin/certificates/approve", response_model=schemas.CertificateResponse)
def approve_certificate(req: schemas.CertificateApproveRequest, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Acesso negado")
    
    cert = db.query(models.Certificate).filter(models.Certificate.id == req.id).first()
    if not cert:
        raise HTTPException(status_code=404, detail="Solicitação não encontrada")
    
    if req.approve:
        cert.status = "approved"
        cert.issued_at = datetime.now(timezone.utc)
    else:
        cert.status = "denied"
    
    db.commit()
    db.refresh(cert)
    return cert

@app.get("/admin/stats")
def get_admin_stats(db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Acesso negado.")
    
    total_users = db.query(models.User).count()
    pro_users = db.query(models.User).filter(models.User.subscription_tier == models.SubscriptionTier.PRO).count()
    premium_users = db.query(models.User).filter(models.User.subscription_tier == models.SubscriptionTier.PREMIUM).count()
    total_xp = db.query(func.sum(models.User.xp)).scalar() or 0
    
    return {
        "total_users": total_users,
        "pro_users": pro_users,
        "premium_users": premium_users,
        "total_xp": total_xp
    }

@app.put("/admin/users/{user_id}/upgrade", response_model=schemas.UserResponse)
def upgrade_user(user_id: int, tier: str, days: int = 30, mode: str = "set", db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Acesso negado. Apenas administradores.")
        
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    
    tier_upper = tier.upper()
    if tier_upper == "FREE":
        user.subscription_tier = models.SubscriptionTier.FREE
        user.subscription_expires_at = None
    else:
        # Determine the target tier
        target_tier = models.SubscriptionTier.PRO if tier_upper == "PRO" else models.SubscriptionTier.PREMIUM
        if tier_upper not in ["PRO", "PREMIUM"]:
             raise HTTPException(status_code=400, detail="Plano inválido. Use free, pro ou premium.")
        
        user.subscription_tier = target_tier
        
        # Calculate new expiration
        base_date = datetime.now(timezone.utc)
        
        # If mode is 'add' and user already has this tier or better, and isn't expired, add to current date
        if mode == "add" and user.subscription_expires_at:
            # Ensure aware comparison
            current_expiry = user.subscription_expires_at
            if current_expiry.tzinfo is None:
                current_expiry = current_expiry.replace(tzinfo=timezone.utc)
                
            if current_expiry > base_date:
                base_date = current_expiry
        
        user.subscription_expires_at = base_date + timedelta(days=days)
        
    db.commit()
    db.refresh(user)
    return user

@app.put("/admin/users/{user_id}/toggle-admin", response_model=schemas.UserResponse)
def toggle_admin(user_id: int, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Acesso negado.")
    
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
        
    # Prevent self-demotion to avoid losing admin access
    if user.id == current_user.id:
        raise HTTPException(status_code=400, detail="Você não pode remover seu próprio acesso administrativo.")
        
    user.is_admin = not user.is_admin
    db.commit()
    db.refresh(user)
    return user
        
    db.commit()
    db.refresh(user)
    return user

# --- MODULE ADMIN ---

@app.post("/admin/modules", response_model=schemas.ModuleResponse)
def create_module(module: schemas.ModuleCreate, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Acesso negado.")
    db_module = models.Module(**module.dict())
    db.add(db_module)
    db.commit()
    db.refresh(db_module)
    return db_module

@app.put("/admin/modules/{module_id}", response_model=schemas.ModuleResponse)
def update_module(module_id: int, module_update: schemas.ModuleUpdate, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Acesso negado.")
    db_module = db.query(models.Module).filter(models.Module.id == module_id).first()
    if not db_module:
        raise HTTPException(status_code=404, detail="Módulo não encontrado")
    
    update_data = module_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_module, key, value)
    
    db.commit()
    db.refresh(db_module)
    return db_module

@app.delete("/admin/modules/{module_id}")
def delete_module(module_id: int, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Acesso negado.")
    db_module = db.query(models.Module).filter(models.Module.id == module_id).first()
    if not db_module:
        raise HTTPException(status_code=404, detail="Módulo não encontrado")
    
    db.delete(db_module)
    db.commit()
    return {"message": "Módulo excluído com sucesso"}

@app.post("/admin/modules/{module_id}/delete") # Support for existing frontend calls using POST to delete
def delete_module_post(module_id: int, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    return delete_module(module_id, db, current_user)
