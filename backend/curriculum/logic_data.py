# backend/curriculum/logic_data.py

LOGIC_LESSONS = [
    {
        "order": 1,
        "title": "0.1 A Bíblia: O que são Variáveis?",
        "content": """# A Bíblia da Forja: Caixas Mágicas

Imagine que o computador é um galpão vazio. Se você jogar um arquivo lá dentro sem rotular, ele se perde. **Variáveis** são caixas de papelão onde escrevemos uma etiqueta (Nome) e guardamos o conteúdo (Valor).

### 📝 Modelo para Estudo (Copie e Memorize)
```python
jogador = "Gabriel"
vidas = 3
```

### 🔍 Explicação Técnica: A Etiqueta e o Conteúdo
- **`jogador`**: É o nome da variável (a etiqueta da caixa).
- **`=`**: É o comando de atribuição. Ele diz: "Guarde o que está na direita dentro da caixa da esquerda".
- **`"Gabriel"`**: É o valor. Como é um texto, usamos aspas.
- **`3`**: É um número. Números não precisam de aspas!

### 🏗️ No Mundo Real
O nome do seu contato no WhatsApp. A etiqueta da caixa é "Mãe". O número do celular salvo lá dentro é o Valor. Se o telefone dela mudar, você só abre a caixa e troca o número.

**Sua Missão:** Crie uma variável chamada `nome_do_projeto` e guarde nela o texto `'ForgeAutomation'`. Depois, imprima o valor.
""",
        "starter_code": "nome_do_projeto = 'ForgeAutomation'\nprint(nome_do_projeto)",
        "expected_output": "ForgeAutomation",
        "xp_reward": 15
    },
    {
        "order": 2,
        "title": "0.2 A Bíblia: Prints e Inputs",
        "content": """# A Bíblia da Forja: A Boca e os Ouvidos

O computador é cego, surdo e mudo até você dar a ele a capacidade de falar e ouvir.

### 📝 Modelo para Estudo (Copie e Memorize)
```python
print("Olá!") # A Boca
nome = input("Quem é você? ") # O Ouvido
```

### 🔍 Explicação Técnica: O Fluxo de Dados
- **`print()`**: Cospe informações na tela para o usuário ver.
- **`input()`**: Faz o programa travar e esperar o usuário digitar algo.
- **`nome = input(...)`**: "Pesca" o que o usuário digitou e guarda na variável `nome`.

### 🏗️ No Mundo Real
Sabe quando você entra na Netflix e aparece "Quem está assistindo?". Um desenvolvedor mandou o servidor dar um `print()` dessa frase. Quando você clica e digita seu perfil, o sistema usa um `input()`.

**Sua Missão:** Pergunte ao usuário seu nome favorito e imprima a mensagem: `Nome favorito: [valor]`.
""",
        "starter_code": "favorito = input('Qual seu nome favorito? ')\nprint('Nome favorito:', favorito)",
        "expected_output": "Nome favorito:",
        "xp_reward": 20
    },
    {
        "order": 3,
        "title": "0.3 A Bíblia: IF/ELSE (O Segurança)",
        "content": """# A Bíblia da Forja: O Segurança da Balada

O código normal corre linha por linha. O `if` (SE) ensina o código a tomar decisões baseadas na situação atual.

### 📝 Modelo para Estudo (Copie e Memorize)
```python
if idade >= 18:
    print("Pode Entrar")
else:
    print("Barrado!")
```

### 🔍 Explicação Técnica: A Regra do Se
- **`if`**: Testa uma condição.
- **`else`**: É o plano B. Só roda se o `if` falhar.
- **Indentação**: O espaço à esquerda é o que diz ao Python o que faz parte da decisão.

### 🏗️ No Mundo Real
O leitor magnético do seu Vale Alimentação. **SE (if)** tiver saldo, ele acende verde. **SENÃO (else)**, ele apita vermelho e bloqueia a catraca.

**Sua Missão:** Defina `saldo = 50`. Se o saldo for maior que 20, imprima `Compra Autorizada`. Senão, imprima `Saldo Insuficiente`.
""",
        "starter_code": "saldo = 50\nif saldo > 20:\n    print('Compra Autorizada')\nelse:\n    print('Saldo Insuficiente')",
        "expected_output": "Compra Autorizada",
        "xp_reward": 25
    },
    {
        "order": 4,
        "title": "0.4 A Bíblia: Listas [ ] (A Mochila)",
        "content": """# A Bíblia da Forja: Sua Mochila Mágica

Em vez de criar mil caixas separadas, você pode criar uma bolsa gigante `[ ]` para guardar várias coisas de uma vez.

### 📝 Modelo para Estudo (Copie e Memorize)
```python
mochila = ["Espada", "Escudo", "Poção"]
```

### 🔍 Explicação Técnica: A Contagem
- **`[]`**: Define uma Lista.
- **Posição 0**: O primeiro item está sempre na gaveta ZERO, não na um! 
- Ex: `mochila[0]` é a "Espada".

### 🏗️ No Mundo Real
O carrinho de compras da Amazon. É uma lista única onde você joga todos os produtos.

**Sua Missão:** Crie uma lista chamada `ferramentas` com `'Martelo'` e `'Picareta'`. Imprima a lista.
""",
        "starter_code": "ferramentas = ['Martelo', 'Picareta']\nprint(ferramentas)",
        "expected_output": "['Martelo', 'Picareta']",
        "xp_reward": 30
    }
]
