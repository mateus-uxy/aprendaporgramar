# backend/curriculum/python_data.py

PYTHON_LESSONS = [
    {
        "order": 1,
        "title": "1.1 O Código que Fala (Print)",
        "content": """# O Nascimento da Automação

No **ForgeAutomation**, seu primeiro passo é dar voz ao sistema. Para isso, usamos a função `print()`. 

### 📝 Modelo para Estudo (Copie e Memorize)
```python
print("Texto que você quer mostrar")
```

### 🔍 Explicação Técnica: O que o código faz?
- **`print`**: É o nome da função. Imagine que é um comando "Diga isto!".
- **`()` (Parênteses)**: Tudo o que estiver dentro deles é o que o comando vai processar. Sem os parênteses, o Python não sabe o que imprimir.
- **`""` (Aspas)**: Elas indicam que o conteúdo é um texto (chamamos de String). Se você esquecer as aspas, o Python vai achar que você está tentando usar o nome de outra coisa e dará erro.

### 🏗️ Como isso constrói nosso Projeto?
No **ForgeAutomation**, usaremos o `print` como o **Painel de Log**. Ele avisará quando um arquivo for movido, quando um erro ocorrer ou quando a limpeza terminar. É o nosso terminal de controle visual.

**Sua Missão:** Ligue os motores. Use o `print` para exibir a mensagem: `ForgeAutomation Ativo`.
""",
        "starter_code": "print('ForgeAutomation Ativo')",
        "expected_output": "ForgeAutomation Ativo",
        "xp_reward": 20
    },
    {
        "order": 2,
        "title": "1.2 Criando Gavetas (Variáveis)",
        "content": """# Armazenando Informações do Projeto

Para automatizar, o sistema precisa guardar o nome do usuário e o caminho das pastas. Fazemos isso com **Variáveis**.

### 📝 Modelo para Estudo (Copie e Memorize)
```python
nome_da_variavel = "Valor da Informação"
```

### 🔍 Explicação Técnica: Como montar o código?
1. **`nome_da_variavel`**: Você escolhe o nome. Deve ser simples e sem espaços (use `_`).
2. **`=` (Sinal de Atribuição)**: Pense nele como uma seta `<-`. Ele pega o que está na direita e guarda no que está na esquerda.
3. **`"Valor"`**: É a informação que você está guardando (o conteúdo da gaveta).

### 🏗️ Como isso constrói nosso Projeto?
No **ForgeAutomation**, as variáveis serão as **Configurações de Rota**. Elas vão guardar onde estão os arquivos e para onde eles devem ir.

**Sua Missão:** Vamos definir o mestre da forja. Crie uma variável chamada `mestre` com o valor `'Seu Nome'` e depois use o `print` para mostrar: `Mestre da Forja: [mestre]`.
""",
        "starter_code": "mestre = 'Seu Nome'\nprint('Mestre da Forja:', mestre)",
        "expected_output": "Mestre da Forja:",
        "xp_reward": 25
    },
    {
        "order": 3,
        "title": "1.3 Números e Calculadoras",
        "content": """# Contando o Trabalho da Automação

Uma automação precisa saber quantos arquivos processou. Para isso, usamos números, que no Python não precisam de aspas.

### 📝 Modelo para Estudo (Copie e Memorize)
```python
arquivos_limpos = 10
espaco_liberado = 1.5
```

### 🔍 Explicação Técnica: Tipos de Dados
- **Inteiros (`int`)**: Números inteiros (10, 50, 100). Usados para contar unidades (arquivos, pastas).
- **Decimais (`float`)**: Números com ponto (`.`). Usados para tamanhos (1.5 GB, 0.8 MB). No código, **nunca use vírgula** para números decimais!

### 🏗️ Como isso constrói nosso Projeto?
No **ForgeAutomation**, os números servirão como o nosso **Contador de Performance**. Eles dirão ao usuário quanto tempo e espaço ele economizou.

**Sua Missão:** Defina que temos `100` arquivos para limpar e que `0` foram limpos por enquanto. Imprima o total.
""",
        "starter_code": "total_arquivos = 100\narquivos_limpos = 0\nprint('Total de arquivos:', total_arquivos)",
        "expected_output": "Total de arquivos: 100",
        "xp_reward": 25
    },
    {
        "order": 4,
        "title": "1.4 Perguntando ao Usuário (Input)",
        "content": """# Interatividade com o Operador

Para que a automação não seja "burra", ela deve perguntar qual pasta deve ser limpa. Usamos o comando `input()`.

### 📝 Modelo para Estudo (Copie e Memorize)
```python
resposta = input("Qual sua dúvida? ")
```

### 🔍 Explicação Técnica: O fluxo de dados
1. **`input()`**: O programa para tudo e espera você digitar algo e apertar ENTER.
2. **Dentro do `()`**: O texto que aparece para o usuário saber o que digitar.
3. **`resposta =`**: Tudo o que o usuário digitar será "pescado" e guardado na variável `resposta`.

### 🏗️ Como isso constrói nosso Projeto?
No **ForgeAutomation**, o `input` será o nosso **Comando de Direção**. O usuário dirá: "Limpe a pasta Downloads" e o script saberá exatamente o que fazer.

**Sua Missão:** Pergunte ao usuário qual o nome da pasta a ser organizada. Salve em uma variável e imprima: `Diretório escolhido: [nome]`.
""",
        "starter_code": "pasta = input('Qual pasta organizar? ')\nprint('Diretório escolhido:', pasta)",
        "expected_output": "Diretório escolhido:",
        "xp_reward": 30
    },
    {
        "order": 5,
        "title": "1.5 Chaves de Segurança (Booleanos)",
        "content": """# Ligado ou Desligado?

Automações precisam de travas de segurança. Usamos `True` (Verdadeiro) ou `False` (Falso).

### 📝 Modelo para Estudo (Copie e Memorize)
```python
seguranca_ativa = True
```

### 🔍 Explicação Técnica: Valores de Verdade
- **`True`**: Significa que uma regra está valendo ou um sensor detectou algo.
- **`False`**: Significa que a regra está desligada.
- **Dica de Ouro**: A primeira letra **DEVE ser maiúscula**. `true` (minúsculo) não funciona em Python!

### 🏗️ Como isso constrói nosso Projeto?
No **ForgeAutomation**, usaremos isso como a **Chave Geral**. Se o `modo_seguro` for `True`, nenhum arquivo será deletado permanentemente, apenas movido.

**Sua Missão:** Crie uma variável `modo_seguro` e defina como `True`. Imprima o status.
""",
        "starter_code": "modo_seguro = True\nprint('Segurança:', modo_seguro)",
        "expected_output": "Segurança: True",
        "xp_reward": 30
    },
    {
        "order": 6,
        "title": "2.1 O Tomador de Decisão (IF)",
        "content": """# O Cérebro da Lógica

Agora a mágica acontece. O `if` (Se) decide se o código deve fazer algo ou ignorar.

### 📝 Modelo para Estudo (Copie e Memorize)
```python
if condicao:
    faca_algo()
```

### 🔍 Explicação Técnica: A Regra do Bloco
1. **`if`**: A palavra que inicia o teste.
2. **`:` (Dois pontos)**: Indica que a pergunta terminou e o que vem abaixo é a consequência.
3. **Indentação (Espaço)**: O código abaixo do `if` deve ter um espaço à esquerda (4 espaços ou 1 TAB). Isso diz ao Python: "Este código só roda se o IF for verdade".

### 🏗️ Como isso constrói nosso Projeto?
No **ForgeAutomation**, o `if` será o **Filtro de Arquivos**. "Se o arquivo terminar em .exe, mova para a pasta Programas".

**Sua Missão:** Se a variável `modo_seguro` for `True`, imprima: `Limpando sem deletar nada!`.
""",
        "starter_code": "modo_seguro = True\nif modo_seguro:\n    print('Limpando sem deletar nada!')",
        "expected_output": "Limpando sem deletar nada!",
        "xp_reward": 40
    },
    {
        "order": 7,
        "title": "2.2 O Caminho Alternativo (Else)",
        "content": """# Lidando com o Lado Oposto

O `else` (Senão/Caso Contrário) é o que acontece quando o `if` falha.

### 📝 Modelo para Estudo (Copie e Memorize)
```python
if condicao:
    faca_isso()
else:
    faca_aquilo()
```

### 🔍 Explicação Técnica: O Par Perfeito
- O `else` nunca anda sozinho, ele sempre vem depois de um `if`.
- Ele **não tem condição** (parênteses), porque ele é o "resto". Se o IF não for verdade, ele roda automaticamente.

### 🏗️ Como isso constrói nosso Projeto?
No **ForgeAutomation**, usaremos isso no **Validador de Acesso**. Se a senha estiver correta, limpe. Senão (`else`), avise que o acesso foi negado.

**Sua Missão:** Defina `acesso` como `False`. Use `if/else` para imprimir 'Liberado' ou 'Bloqueado'.
""",
        "starter_code": "acesso = False\nif acesso:\n    print('Liberado')\nelse:\n    print('Bloqueado')",
        "expected_output": "Bloqueado",
        "xp_reward": 40
    },
    {
        "order": 8,
        "title": "2.3 Várias Opções (Elif)",
        "content": """# O Organizador de Pastas

Para organizar vários tipos de arquivos, usamos o `elif`.

### 📝 Modelo para Estudo (Copie e Memorize)
```python
if tipo == "A":
    ...
elif tipo == "B":
    ...
else:
    ...
```

### 🔍 Explicação Técnica: A Escada de Decisões
- O Python testa o primeiro `if`. Se falhar, tenta o `elif`. Se todos falharem, cai no `else`.
- Você pode ter quantos `elif` quiser (centenas, se precisar!).

### 🏗️ Como isso constrói nosso Projeto?
Este é o coração do **ForgeAutomation Classificador**. Ele olhará a extensão: .jpg vai pra 'Fotos', .pdf vai pra 'Documentos', etc.

**Sua Missão:** Defina `extensao = 'jpg'`. Se for 'jpg', imprima 'FOTOS'. Se for 'pdf', imprima 'DOCUMENTOS'. Senão, imprima 'OUTROS'.
""",
        "starter_code": "extensao = 'jpg'\nif extensao == 'jpg':\n    print('FOTOS')\nelif extensao == 'pdf':\n    print('DOCUMENTOS')\nelse:\n    print('OUTROS')",
        "expected_output": "FOTOS",
        "xp_reward": 45
    },
    {
        "order": 9,
        "title": "2.4 Condições Combinadas (AND)",
        "content": """# Verificação Dupla

Muitas vezes, uma ação precisa de duas verdades. Ex: "Ter o arquivo" E "Ter espaço em disco".

### 📝 Modelo para Estudo (Copie e Memorize)
```python
if condicao1 and condicao2:
    executa()
```

### 🔍 Explicação Técnica: Operadores Lógicos
- **`and`**: Exige que os dois lados sejam `True`. Se um falhar, o código não roda.
- Serve para criar filtros de segurança mais rigorosos na sua automação.

### 🏗️ Como isso constrói nosso Projeto?
No **ForgeAutomation**, usaremos `and` para o **Módulo de Deleção**. "Se o arquivo for antigo" AND "Se o usuário confirmar", então apague.

**Sua Missão:** Defina `confirmou = True` e `eh_admin = True`. Se ambos forem verdade, imprima 'Deletando...'.
""",
        "starter_code": "confirmou = True\neh_admin = True\nif confirmou and eh_admin:\n    print('Deletando...')",
        "expected_output": "Deletando...",
        "xp_reward": 50
    },
    {
        "order": 10,
        "title": "2.5 Repetição Automática (While)",
        "content": """# Processando em Massa (O Loop)

A alma da automação é repetir o trabalho pesado. O `while` (Enquanto) faz isso.

### 📝 Modelo para Estudo (Copie e Memorize)
```python
while condicao:
    faz_trabalho()
    muda_condicao()
```

### 🔍 Explicação Técnica: O Ciclo de Trabalho
1. **Pergunta**: O `while` pergunta: "A condição ainda é verdade?".
2. **Execução**: Se sim, ele roda o código indentado.
3. **Atualização**: É vital mudar algo (como diminuir um contador), senão o loop nunca para (Loop Infinito!).

### 🏗️ Como isso constrói nosso Projeto?
No **ForgeAutomation**, o `while` será o nosso **Processador de Listas**. Ele pegará uma lista de 1000 arquivos e processará um por um até o último.

**Sua Missão:** Vamos simular a limpeza de 5 arquivos. Use o `while` para imprimir 'Arquivo limpo!' 5 vezes.
""",
        "starter_code": "contador = 5\nwhile contador > 0:\n    print('Arquivo limpo!')\n    contador = contador - 1",
        "expected_output": "Arquivo limpo!",
        "xp_reward": 50
    }
]
