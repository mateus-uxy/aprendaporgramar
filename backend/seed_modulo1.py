import os
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Module, Lesson

# Base path for DB
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'sql_app.db')
DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
db = SessionLocal()

def clear_old_lessons():
    # Remove all existing lessons to start fresh with the new architecture
    db.query(Lesson).delete()
    db.commit()
    print("Lições antigas removidas.")

def seed_modules():
    # Enforce 3 Main Modules exist
    py = db.query(Module).filter_by(abbreviation="PY").first()
    jv = db.query(Module).filter_by(abbreviation="JV").first()
    lu = db.query(Module).filter_by(abbreviation="LU").first()
    return py, jv, lu

def insert_lessons(py, jv, lu):
    lessons = []
    
    # ==========================================
    # MODULO 1: PYTHON (Aulas 1 a 5) - ULTRA SIMPLES P/ INICIANTES
    # ==========================================
    lessons.extend([
        Lesson(
            title="1. A Bíblia: O que são Variáveis?",
            module_id=py.id,
            order=1,
            xp_reward=20,
            expected_output="Caixa de texto",
            starter_code="# Apenas clique em EXECUTAR CÓDIGO para concluir esta leitura!\nprint('Caixa de texto')",
            content='''## 📖 A Bíblia da Programação

Bem-vindo ao início absoluto da sua jornada! Vamos esquecer os códigos por um segundo. Precisamos entender o coração de tudo: **As Variáveis**.

> **A METÁFORA DA CAIXA**
> Imagine que você está arrumando seu quarto. Você pega caixas de papelão e escreve nelas com uma caneta. Numa caixa você escreve "Brinquedos", na outra você escreve "Sapatos". 
> 
> Na programação, uma **Variável é exatamente isso: uma caixa vazia com uma etiqueta**. Nós usamos essas "caixas" no computador para organizar e guardar pedaços de informações.

O legal é que você pode guardar números, textos, ou qualquer coisa lá dentro, e trocar o que está lá quando quiser (por isso ela "varia", entendeu?).

### 🧑‍💻 Como ler um código?
Quando você vira programador, você aprende a dar nome pras caixas. Exemplos:
* `idade = 20` (Criou a caixa "idade" e botou 20 lá dentro)
* `saldo = 50` (Criou a caixa "saldo" e botou 50 lá dentro)

Nesta lição, você não precisa programar nada. Só leia com calma e clique em **EXECUTAR CÓDIGO** para passarmos para a ação real!'''
        ),
        Lesson(
            title="2. Criando sua primeira Caixa",
            module_id=py.id,
            order=2,
            xp_reward=30,
            expected_output="10",
            starter_code="# Mude o número da caixa de 5 para 10\nnumero_secreto = 5\n\n# O comando abaixo vai olhar o que tem na caixa e mostrar na tela negra\nprint(numero_secreto)",
            content='''## 📦 Mão na massa

Lembra das caixas de papelão da lição anterior? Agora vamos criar a sua primeira na vida real do computador!

Em Python, a gente usa o **sinal de igual (=)** de um jeito totalmente diferente da escola. Na programação, o igual (!) não serve pra matemática. Ele serve para mandar guardar coisas!

> **REGRA GERAL**
> O sinal `=` significa: **"Guarde o que está na direita, dentro da variável da esquerda!"**

### 🧑‍💻 Sua Missão Prática:

No código que está do seu lado direito, nós criamos uma variável (caixa) chamada `numero_secreto` e usando o sinal de igual, mandamos botar o número **5** dentro dela.

A palavra especial `print` é apenas a forma do computador "cuspir" pra você na tela preta (terminal) o que tem lá.

O sistema está pedindo para você soltar o número **10**.
Vá no editor de código ali em cima, apague o número 5, escreva 10 no lugar, e clique em **EXECUTAR CÓDIGO**. Você consegue!'''
        ),
        Lesson(
            title="3. Guardando Palavras (O Segredo das Aspas)",
            module_id=py.id,
            order=3,
            xp_reward=40,
            expected_output="Maria",
            starter_code="# Troque o nome Joao por Maria\nnome = 'Joao'\n\n# Vamos ver o resultado\nprint(nome)",
            content='''## 🔤 O Computador é confuso!

O cérebro do computador é muito literal. Ele precisa de uma ajudinha sua para entender a diferença entre um NÚMERO e um TEXTO comum.

Se você mandar o computador guardar uma letra sem avisar, ele vai surtar achando que é mágica ou um comando proibido.

> **O SEGREDO DAS ASPAS**
> Sempre que formos guardar um Texto, Palavra ou Nome (que chamamos de **String**), somos obrigados a colocar a frase inteira esmagada entre apóstrofos (aspas simples `'`) ou aspas duplas `"`.
> 
> * **Errado:** `nome = Maria` (O computador vai bugar tentando calcular Maria)
> * **Correto:** `nome = 'Maria'` (Isso é apenas um texto na caixa)

### 🧑‍💻 Missão Prática:

Temos a caixa com a etiqueta `nome`. Ela está com o texto `'Joao'` guardado.
Sua missão para passar de fase é apagar a palavra Joao e escrever `'Maria'` dentro das mesmas aspas! Clique para rodar e veja a tela!'''
        ),
        Lesson(
            title="4. A Máquina de Somar",
            module_id=py.id,
            order=4,
            xp_reward=50,
            expected_output="50",
            starter_code="# Troque o valor do Pedaço 1 para um número que faça a soma total dar 50\npedaco_1 = 10\npedaco_2 = 25\n\nresultado = pedaco_1 + pedaco_2\nprint(resultado)",
            content='''## ➕ Somando as Caixas

Sabe o que é mais legal da programação? A matemática é o próprio computador que faz, você só tem que dar as ordens!

Podemos pegar duas "caixas" que contêm números, mandar o Python somar o conteúdo das duas, e jogar num piscar de olhos a resposta dentro de uma TERCEIRA caixa nova!

> **MÁGICA AUTOMÁTICA**
> Quando dizemos `resultado = a + b`, o Python não guarda a letra "a" nem "b". Ele espia lá dentro das caixas iniciais, soma os números delas, e guarda só o número finalão na caixa "resultado".

### 🧑‍💻 Sua Missão Crítica:

Olhe o código. Temos o `pedaco_1` valendo **10**, e o `pedaco_2` valendo **25**. A caixa "resultado" soma os dois e imprime (logo, ela imprime 35).

A nossa Forja (o avaliador automático) quer que a resposta final dê **50**.
Altere o primeiro número lá em cima (10) para outro número qualquer que você saiba que somado com 25 resultará exatamente em 50. Clique em rodar ao estar pronto!'''
        ),
        Lesson(
            title="5. Projeto Prático: Meu Primeiro Perfil",
            module_id=py.id,
            order=5,
            xp_reward=100,
            expected_output="30",
            starter_code="# Mude os valores\nnome = 'Seu Nome'\nidade = 0\n\n# Apenas aperte executar\nprint('Nome do Aluno:')\nprint(nome)\nprint('Idade:')\nprint(idade)",
            content='''## ⭐ A Prova de Fogo

Que vitória incrível ter você aqui! Vamos testar se fomos bons parceiros nesta jornada?

Nesta lição nós testaremos tudo que você estudou desde o zero.

> **REVISÃO RÁPIDA**
> * Variáveis são caixas (ex: `idade = 5`).
> * O sinal de igual (`=`) joga coisas para dentro da caixa.
> * Textos PRECISAM de aspas (ex: `'Lucas'`). Números não.
> * Você printa informações na tela usando a mágica `print(nome)`.

### 🧑‍💻 A Missão do Projeto:

Eu criei o modelo de um sistema de cadastro, com as antigas variáveis de **nome** e **idade**.
O sistema para te promover para o Módulo 2 está esperando que a caixa idade possua exatos **30**. 

1. Mova a linha `idade = 0` para `idade = 30` (sem usar aspas, é um número!).
2. Mude o "Seu Nome" para o seu de verdade (com aspas, lembre-se!).
3. Clique em Executar e vamos para a grande fase 2!'''
        )
    ])

    # ==========================================
    # MODULO 1: JAVA (Aulas 1 a 5)
    # ==========================================
    lessons.extend([
        Lesson(
            title="1. A Bíblia do Java: Mais Caixas!",
            module_id=jv.id,
            order=1,
            xp_reward=20,
            expected_output="Bem vindo",
            starter_code="class Main {\n    public static void main(String[] args) {\n        // Apenas clique em EXECUTAR CÓDIGO\n        System.out.println(\"Bem vindo\");\n    }\n}",
            content='''## 📖 A Matemática das Fábricas

Se você já viu as lições iniciais de Python, já sabe que variáveis são como **Caixas de Papelão** guardando informações.

> **O SUSTO DO JAVA**
> Java não é como o Python. Java é uma linguagem construída para criar jogos pesados como Minecraft e sistemas de Bancos (Itaú, Bradesco).
>
> Por ser tão seguro, ele te **obriga** a escrever muito mais texto só para criar uma caixinha, para ter certeza absoluta de que você sabe o que está fazendo.

Em Java, todo código TEM que viver dentro de uma `class` (uma Fábrica), e essa Fábrica precisa ter um motor principal chamado `public static void main` para poder funcionar.
Não se assuste com esses nomes difíceis agora, eles são apenas a "casca" obrigatória.

### 🧑‍💻 Sua Primeira Missão:
Para exibir algo na tela em Java, a gente não digita apenas `print`. Nós dizemos ao sistema:
`System.out.println("Texto");`

Note também que **TODA linha em Java deve acabar com um Ponto e Vírgula (`;`)**.
Não precisa digitar nada, apenas contemple, respire fundo, e clique em Executar para começarmos!'''
        ),
        Lesson(
            title="2. A Régua do Java (Os Tipos Rigosos)",
            module_id=jv.id,
            order=2,
            xp_reward=30,
            expected_output="10",
            starter_code="class Main {\n    public static void main(String[] args) {\n        // Troque o 5 pelo numero 10\n        int vidas = 5;\n        \n        System.out.println(vidas);\n    }\n}",
            content='''## 🧱 A Alfândega de Variáveis

Lembra que as Variáveis são caixas?
No Java, você não pode simplesmente criar uma caixa e jogar coisas lá. O Java te obriga a **colar uma etiqueta avisando exatamente o tipo do objeto** antes de guardar. 

Se a caixa for de números e você tentar colocar uma palavra nela, a fábrica explode e o jogo crasha!

> **O TIPO INTEIRO (int)**
> Para criar uma caixa que guarda apenas números (sem vírgula), nós escrevemos a palavra `int` antes do nome da caixa.
> * Exemplo: `int idade = 20;`

### 🧑‍💻 Missão Prática:
A fábrica de um jogo criou a variável `vidas` carimbada como `int` (inteiro), e botou o valor **5** lá dentro.

A nossa plataforma de avaliação quer que você mostre o número **10**.
Vá no editor de código ali em cima, apague o número 5, escreva **10** no lugar (cuidado para não apagar o `;`), e clique em EXECUTAR!'''
        ),
        Lesson(
            title="3. Os Textos com Letra Maiúscula",
            module_id=jv.id,
            order=3,
            xp_reward=40,
            expected_output="Java",
            starter_code="class Main {\n    public static void main(String[] args) {\n        // Troque Roblox por Java\n        String nomeDoJogo = \"Roblox\";\n        \n        System.out.println(nomeDoJogo);\n    }\n}",
            content='''## 🔤 Caixas de Texto (A String)

Acabamos de ver que o tipo de caixa `int` serve para guardar números. 
E se quisermos guardar o nome do jogador? 

Aqui o Java é extremamente exigente:

> **O TIPO TEXTO (String)**
> Você precisa usar a palavra `String` (obrigatoriamente com a letra S maiúscula).
> 
> Além disso, o próprio texto dentro da caixa **EXIGE** sempre aspas duplas: `"texto"` (Apenas uma aspa simples causará erros no Java).
> * Exemplo correto: `String heroi = "Batman";`

### 🧑‍💻 Missão:
O código ali do lado está imprimindo o texto "Roblox" através da variável `nomeDoJogo`.
Sua missão de hoje é impressionar o chefe da nossa fábrica: apague a palavra Roblox (mas mantenha as aspas duplas!) e escreva **Java**. Clique em excutar código.'''
        ),
        Lesson(
            title="4. O Motor de Contas",
            module_id=jv.id,
            order=4,
            xp_reward=50,
            expected_output="50",
            starter_code="class Main {\n    public static void main(String[] args) {\n        int saldo = 100;\n        int compra = 50;\n        \n        // O servidor acha que a resposta certa é 50\n        int total = saldo + compra;\n        System.out.println(total);\n    }\n}",
            content='''## 🏦 Matemática de Fábrica

A matemática no Java precisa seguir a regra da alfândega.
Se pegarmos duas caixas do tipo número int (`int a = 10` e `int b = 5`) e somarmos elas, a terceira caixa obrigatoriamente também tem que nascer com o crachá do tipo int: `int total = a + b;`.

> **UMA REGRA DE OURO DA PROGRAMAÇÃO**
> Todo computador faz a mágica acontecer *da direita para a esquerda*.
> 
> * No comando `int total = saldo - compra;`
> * O Java primeiro espia os números de `saldo` e `compra`, depois resolve a continha, e **SÓ ENTÃO** cospe a resposta dentro da caixa à esquerda do sinal de iguá (`total`).

### 🧑‍💻 Desafio:
O código tem um erro lógico grave. A variável `total` está **somando** (`+`) o saldo (100) com a compra (50), o que joga o valor 150 na tela. 
Mas a compra gasta dinheiro, e o servidor requer que o seu código retorne na tela a resposta de **50**.
Troque o sinal de `+` pelo sinal correto de subtração (`-`) e execute seu reparo com sucesso!'''
        ),
        Lesson(
            title="5. PROJETO: Terminal Bancário",
            module_id=jv.id,
            order=5,
            xp_reward=100,
            expected_output="Sr. Bruce, Saldo: 500",
            starter_code="class Main {\n    public static void main(String[] args) {\n        String nome = \"Ninguem\";\n        int deposito = 0;\n        \n        // Nao mexa nesta linha final\n        System.out.println(nome + \", Saldo: \" + deposito);\n    }\n}",
            content='''## 🏛️ A Cola Universal (Sinal de +)

Parabéns!!! Final do primeiro nível do Monstro Java! Se você chegou até aqui, você já sabe o que é uma variável e a diferença de `int` para `String`.

Uma última ferramenta essencial de qualquer programador em Java, é saber "colar" um texto estático junto com o valor de uma caixa na mesma frase.

> **A COLA NO JAVA**
> Se você tem um bloco Lego vermelho e quer juntar com outro, a cola que usamos no Java é o próprio **sinal de Mais `+`**.
> O Java é esperto. Se ele ver o `+` entre textos e palavras, ele decide apenas **"grudar"** eles, invés de somar numéricamente.
> * Exemplo: `"Ola " + nomeDaPessoa`

### 🧑‍💻 Avaliação Final:
Nosso cliente bilionário está querendo que seu saldo bancário apareça na tela:
O sistema do banco está esperando receber literalmente a frase: `Sr. Bruce, Saldo: 500`

Seu dever: **Mude o valor** das variáveis já criadas lá em cima para que no final, ao usar a máquina de cola do `System.out.println`, a variação produza exatemente as palavras mágicas (`nome` deve ser `"Sr. Bruce"`, e `deposito` o valor 500 sem aspas). 

Avance para o Próximo Módulo ao conseguir!'''
        )
    ])

    # ==========================================
    # MODULO 1: LUA (Aulas 1 a 5)
    # ==========================================
    lessons.extend([
        Lesson(
            title="1. A Bíblia: A Linguagem dos Jogos",
            module_id=lu.id,
            order=1,
            xp_reward=20,
            expected_output="Logando servidor...",
            starter_code="-- Este é um comentario em LUA. Vários tracinhos seguidos não afetam o código!\nprint('Logando servidor...')",
            content='''## 🌙 Porque a Lua Gira em torno dos Jogos?

Você deve ter notado algo interessante sobre o nome da Trilha. Lua foi inventada no Brasil!
E se você joga nomes grandes como Roblox, World of Warcraft, ou GTA FiveM, você está cercado por programadores LUA sem saber.

A magia do Lua é que ela é super **Leve**. Ela não é uma ferramenta para criar os monstros do seu jogo ou a placa de luz. 
Ela nasceu para viver escondida dentro desse cenário todo, dando ordens rápidas pra ele do tipo: "Se a vida do boss acabar, dê a espada pro Jogador e faça o céu ficar vermelho".

> **O RETORNO À SIMPLICIDADE**
> Diferente do Java (com sua fábrica assustadora), no Lua nós somos tão livres quanto no Python. Nós simplesmente chegamos de sola escrevendo a ordem na primeira linha e acabou.

### 🧑‍💻 Sua Ordem Incial:
Para imprimir coisas na tela (mandar textos que ficam no terminal pra gente monitorar o robô), usamos nosso familiar amiguinho `print('Seu texto aqui')`.

Assim como em todos os capítulos introdutórios, nós não criaremos nada agora. Clique no botão de executar e desvende a glória de ver a simulação respondendo!'''
        ),
        Lesson(
            title="2. Variáveis 'Locais'",
            module_id=lu.id,
            order=2,
            xp_reward=30,
            expected_output="15000",
            starter_code="-- Encontre o campo saldo e mude-o para 15000 para logar com sucesso:\nlocal saldo = 0\n\nprint(saldo)",
            content='''## 🔐 O Segredo do Ciberespaço (A palavra local)

Lembre-se da nossa metáfora base: **Uma Variável é uma caixa com etiqueta**, usada o tempo inteiro pra lembrar as estatísticas do jogo ao computador. Puxamos esse dado a todo o instante!

Porém, você vai trabalhar no servidor do Roblox onde tem um bônus de dinheiro rolando entre todos os Scripts do servidor... Tem um gravíssimo defeito:
Se você apenas digitar `saldo = 0`, a sua caixa vira GLOBAL. Ela viaja pela memória do mundo do Roblox esbarrando e "quebrando" o script do amigo que também chamou uma caixa com etiqueta "saldo" no robô e no sistema bancário dele. Ocaus é instantâneo.

> **Regra Suprema do Lua Multiplayer: O local!**
> Para ser um dev digno, 99.9% das vezes você deve trancar as suas caixas na **sua** pasta.
> Somemte quem pode acessá=las no script atual tem acesso!
> Para usar esse cadeado incrível, é mágico: escreva o palavrão `local` e pronto: `local vida = 100`

### 🧑‍💻 Prática Básica:

No programa prático, simulamos o registro de log-on de login do servidor.
O sistema espera que quem ligue tenha `15000` moedas de entrada. O Código já tem o bloqueador `local` atachado corretamente na variável "saldo"!
Altere seu saldo de 0 para 15000 na linha 2. Mande o executar funcionar.'''
        ),
        Lesson(
            title="3. A Bizarra Cola de Palavras (..)",
            module_id=lu.id,
            order=3,
            xp_reward=40,
            expected_output="Vida: 100",
            starter_code="local stats = 'Vida: '\nlocal num = 100\n\n-- Mude o + para OS DOIS PONTINHOS DO LUA pra consertar o jogo:\nprint(stats + num)",
            content='''## 🧩 A Ferramenta Diferentona (Dois Pontos)

Toda vez que quisermos grudar duas palavras, duas caixas com frases ou dois blocos Lego na tela para ficarem encostados juntos e formarem uma leitura amigável, as linguagens usam geralmente o simples símbolo `+`, né?

No LUA, NÃO.
LUA tem trauma com isso: se você colocar um símbolo de cruzinha `+` colado entre textos, o universo vai explodir, ele jura que tentará com violência aplicar continha e equações onde não tem como funcionar. 

> **CONCATENAÇÃO LUA (. e .)**
> A Ferramenta Exclusiva dessa linguagem focada em grudar ou fundir "pedacinhos de caixa de sapato" com números, consiste em apenas colocar os mágicos símbolos `..` entre eles. Dois pingos em linha amigáveis!
> Exemplo na prática de chat: `print("Você curou sua HP " .. "no lago!")`

### 🧑‍💻 Novo Mindset:
Examine que eu propositalmente botei a cruzinha proibida com sinal de mais `+` ali onde eu quis imprimir e misturar o texto da Vida com número cem. Vá e corrija o operador para os pontinhos unidos do Lua e envie os dados em paz testando agora!'''
        ),
        Lesson(
            title="4. Fantasmas de Jogo O Nada virou 'nil'",
            module_id=lu.id,
            order=4,
            xp_reward=50,
            expected_output="nil",
            starter_code="-- Variavel foi descrita vazia, apenas lendo a prancheta de cadastro e indo imbora.\nlocal inventario\n\nprint(inventario)",
            content='''## 👻 Variáveis Vizinhas do Além

Imagine o Player caindo de balão em uma fase nova de Jogo RPG que a espada e a capa se desfizeram. Daí, pedem pro monitor te logar. Quando o sistema abrir sua caixa de Itens no Baú e der com os "burros" na água e a caixa estiver literal, fisicamente e completamente oca sem nenhum número `0`?

> **INVENTÁRIOS VAZIOS = nil**
> Se declaramos uma variável com seu "local nome" (sem usar nenhum sinal de igual) significando que ainda planejávamos achar algo e deixamos limpo, o motor não explodirá no Lua com bug vermelho, ele carimbosamente graneia aquela ausência, aquela coisa esquisita com o nome técnico formal chamado `nil` (Nulo).

### 🧑‍💻 É sério que a missão é isso?

Sim.
Rode seu prêmio ver qual palavrinha maluca printa na console! Isso salvará incontáveis dores te alertando quando o mapa num jogo não achar o carro da polícia invés de destruir a memória!'''
        ),
        Lesson(
            title="5. PROJETO LUA: Simulador de Visor Rápido HUD",
            module_id=lu.id,
            order=5,
            xp_reward=100,
            expected_output="ID: 55 | Energia: 200",
            starter_code="-- Conserte as caixas pra gerar as variaveis vitais e conectores!\nlocal playerID = 0\nlocal energia = 0\n\nlocal hudLine = 'ID: ' .. playerID .. ' | Energia: ' .. energia\nprint(hudLine)",
            content='''## 🎮 Sistema HUD (Mestre!)

Chegando firme ao fim desse módulo abriu todo o horizonte. Do nada ao código executável do LUA, uma base completa é essa interatividade dos ponteirinhos virtuais escondidos: O sistema e as regras globais e a cola pra grudar todas essas regrinhas num menu bonitasso impresso no game pro usuario (vulgo um HUB de Informações em tela)!

Sendo tudo local (nada global solto vazando pelas extremidades para derrubar o chat), só requer sabermos juntar várias informações conectando vários pingos e números (`..`)!

> **REVISANDO SEUS CAJADOS**
> A Caixa com seu nome tem textos trancados (Strings: `local clan="SK"`)
> O Dado int de número local (`local mana = 82`)
> O print grudando (`print("Clan " .. clan)`)

### 🧑‍💻 O Chefe da Dungeon:
Toda engine necessita das váriaveis para o menu logar. Para finalizar: a resposta exigida do backend é `ID: 55 | Energia: 200`. Corrija nas primeiras linhas a identidade para os valores corretos 55 e da vitalidade e clique ao concluir a imersão na forja com maestria!

Parabéns! Fases novas de if, lógica interplanetária aguarda nos próximos desafios nas missões do LVL 2!'''
        )
    ])

    for lesson in lessons:
        db.add(lesson)

    db.commit()
    print("MÓDULO 1: Injeção de 15 novas Aulas (Zero-to-Hero) Concluída com Sucesso!")


if __name__ == "__main__":
    print("Iniciando reconstrução didática do banco...")
    py, jv, lu = seed_modules()
    
    if py and jv and lu:
        clear_old_lessons()
        insert_lessons(py, jv, lu)
        print("Finalizado!")
    else:
        print("Erro: Cadastre os Módulos PY, JV e LU PRIMEIRO antes desse script!")
