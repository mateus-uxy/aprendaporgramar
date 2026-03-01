# backend/curriculum/lua_data.py

LUA_LESSONS = [
    {
        "order": 1,
        "title": "1.1 A Primeira Linha do Script (print)",
        "content": """# Iniciando o PowerPanel

No mundo do FiveM (GTA V), cada modificação começa com um script Lua. Nossa primeira missão é carregar o kernel do **PowerPanel** no console do servidor.

### 📝 Modelo para Estudo (Copie e Memorize)
```lua
print("Sua mensagem aqui")
```

### 🔍 Explicação Técnica: Como o Lua funciona?
- **`print`**: É o comando de saída. No FiveM, ele envia o texto para o terminal preto que o dono do servidor vê.
- **`()" "`**: Diferente de outras linguagens, o Lua é muito direto. Os parênteses envolvem a mensagem, e as aspas indicam que é um texto (String).
- **Sem Ponto e Vírgula**: No Lua, você **não precisa de `;`** no final das linhas. O código fica muito mais limpo e fácil de ler.

### 🏗️ Como isso constrói nosso Projeto?
Este comando será usado para o **Server Log** do seu script. Ele servirá para avisar que o seu sistema de PowerPanel carregou corretamente todos os arquivos do GTA V.

**Sua Missão:** Mande um sinal para o console do servidor. Imprima: `PowerPanel: Versao 1.0 Online`.
""",
        "starter_code": "print('PowerPanel: Versao 1.0 Online')",
        "expected_output": "PowerPanel: Versao 1.0 Online",
        "xp_reward": 20
    },
    {
        "order": 2,
        "title": "1.2 Guardando Informações (Variáveis)",
        "content": """# Registrando o Jogador

Para controlar um servidor de RPG, o script precisa guardar o nome do jogador e a ID dele. Fazemos isso com **Variáveis**.

### 📝 Modelo para Estudo (Copie e Memorize)
```lua
nome_jogador = "Toca do Mago"
id_arma = 120
```

### 🔍 Explicação Técnica: Montando o código
1. **`nome_jogador`**: Este é o nome que você dá para a "caixa". Pode ser qualquer coisa.
2. **`=` (Atribuição)**: Pega o valor na direita e guarda no nome da esquerda.
3. No Lua, as variáveis não têm um "tipo fixo" antes. Você pode guardar texto ou número na mesma variável com facilidade (Tipagem Dinâmica).

### 🏗️ Como isso constrói nosso Projeto?
No **PowerPanel**, as variáveis serão o seu **NATS (Database Temporário)**. Elas guardarão qual carro o jogador deu spawn e qual o status da vida dele em tempo real.

**Sua Missão:** Crie uma variável `modelo_carro` com o valor `'Panto'` e uma `vida` com o valor `100`. Imprima o carro atual.
""",
        "starter_code": "modelo_carro = 'Panto'\nvida = 100\nprint('Carro registrado:', modelo_carro)",
        "expected_output": "Carro registrado: Panto",
        "xp_reward": 25
    },
    {
        "order": 3,
        "title": "1.3 Decisões de Scripting (IF)",
        "content": """# O Gatilho da Lógica

Para criar regras de RP, o script precisa validar ações. "Se o jogador morrer, mande para o hospital". Usamos o `if`.

### 📝 Modelo para Estudo (Copie e Memorize)
```lua
if condicao then
    -- codigo aqui
end
```

### 🔍 Explicação Técnica: A Anatomia do IF
1. **`if ... then`**: É a abertura. "SE tal coisa ENTÃO faça...".
2. **`end`**: Diferente do Python ou Java, o Lua usa a palavra `end` para dizer que o bloco de decisão acabou. **Nunca esqueça o end!**
3. **`--` (Comentários)**: Linhas que começam com `--` são ignoradas pelo script. Servem para você deixar anotações para você mesmo.

### 🏗️ Como isso constrói nosso Projeto?
Este é o **Filtro de Ações**. Ele verificará se o jogador apertou a tecla F1 para abrir o menu do PowerPanel.

**Sua Missão:** Verifique se a variável `vida` é maior que 50. Se sim, imprima 'Status: Saudavel'.
""",
        "starter_code": "vida = 80\nif vida > 50 then\n    print('Status: Saudavel')\nend",
        "expected_output": "Status: Saudavel",
        "xp_reward": 35
    },
    {
        "order": 4,
        "title": "2.1 O Plano B do Servidor (Else)",
        "content": """# Permissões e Negativas

O que acontece se o jogador tentar usar um comando de Admin sem ter permissão? Usamos o `else`.

### 📝 Modelo para Estudo (Copie e Memorize)
```lua
if permissao == "admin" then
    libera()
else
    bloqueia()
end
```

### 🔍 Explicação Técnica: O Caminho de Volta
- O `else` roda apenas quando o `if` é falso. No Lua, ele também deve ser fechado por um único `end` lá no final do bloco.
- Usamos `==` para **Comparar** (perguntar se é igual). Um único `=` serve para **Atribuir** (dar um valor).

### 🏗️ Como isso constrói nosso Projeto?
No **PowerPanel**, o `else` garantirá que o jogador veja a mensagem: "Você não tem permissão para usar este comando", em vez de o script simplesmente não fazer nada.

**Sua Missão:** Verifique a variável `cargo`. Se for 'vip', imprima 'Acesso VIP'. Senão, imprima 'Acesso Comum'.
""",
        "starter_code": "cargo = 'civil'\nif cargo == 'vip' then\n    print('Acesso VIP')\nelse\n    print('Acesso Comum')\nend",
        "expected_output": "Acesso Comum",
        "xp_reward": 40
    },
    {
        "order": 5,
        "title": "2.2 Repetições de Scripting (Repeat)",
        "content": """# Ciclos de Servidor

Alguns processos no FiveM precisam rodar várias vezes, como carregar texturas ou verificar a gasolina do carro. Usamos o `repeat...until`.

### 📝 Modelo para Estudo (Copie e Memorize)
```lua
repeat
    faz_algo()
until condicao_final
```

### 🔍 Explicação Técnica: Rodar até Parar
1. **`repeat`**: Inicia o loop imediatamente.
2. **`until`**: Diz qual a regra para parar. "Repita ISTO ATÉ que tal coisa aconteça".
3. É ótimo para sistemas que precisam de uma confirmação do banco de dados antes de prosseguir.

### 🏗️ Como isso constrói nosso Projeto?
No **PowerPanel**, este loop será o nosso **Carregador de GUI**. Ele tentará desenhar os botões na tela até que o menu esteja 100% carregado para o jogador.

**Sua Missão:** Vamos simular o carregamento de uma barra. Comece em 0 e repita somando +20 até que o valor chegue a 100. Imprima 'Carregando...'.
""",
        "starter_code": "barra = 0\nrepeat\n    barra = barra + 20\n    print('Carregando...')\nuntil barra == 100",
        "expected_output": "Carregando...",
        "xp_reward": 50
    }
]
