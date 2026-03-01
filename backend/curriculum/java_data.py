# backend/curriculum/java_data.py

JAVA_LESSONS = [
    {
        "order": 1,
        "title": "1.1 A Estrutura do Java (Main)",
        "content": """# O Nascimento do Software Profissional

No **EliteTaskMaster**, nosso objetivo é criar uma aplicação robusta. Para isso, o Java exige uma estrutura organizada antes de qualquer linha de código.

### 📝 Modelo para Estudo (Copie e Memorize)
```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Texto aqui");
    }
}
```

### 🔍 Explicação Técnica: A "Planta" do Código
- **`public class Main`**: Todo código Java vive dentro de uma CLASSE. Pense nela como o **arquivo blueprint** da sua aplicação.
- **`public static void main(String[] args)`**: Este é o **Ponto de Entrada**. É onde o sistema operacional "clica" para iniciar o seu programa. Sem isso, nada roda.
- **`System.out.println`**: O comando de saída. `System.out` é o seu terminal, e `println` diz: "Escreva e mude de linha".
- **`;` (Ponto e Vírgula)**: No Java, toda instrução **deve terminar com `;`**. É como o ponto final de uma frase.

### 🏗️ Como isso constrói nosso Projeto?
Este será o **Núcleo de Inicialização** do **EliteTaskMaster**. Aqui carregaremos as configurações e abriremos a janela principal do Gerenciador de Tarefas.

**Sua Missão:** Ligue o núcleo. Imprima: `EliteTaskMaster: Sistema Carregado`.
""",
        "starter_code": "public class Main {\n    public static void main(String[] args) {\n        System.out.println(\"EliteTaskMaster: Sistema Carregado\");\n    }\n}",
        "expected_output": "EliteTaskMaster: Sistema Carregado",
        "xp_reward": 30
    },
    {
        "order": 2,
        "title": "1.2 Definindo Tipos Master (Variáveis)",
        "content": """# Organizando o Gerenciador

Para que o **EliteTaskMaster** funcione, ele precisa guardar o nome do usuário e o número de tarefas. Diferente do Python, o Java exige que você escolha o "formato da gaveta" (Tipo) antes.

### 📝 Modelo para Estudo (Copie e Memorize)
```java
String nome = "João";
int numero = 10;
```

### 🔍 Explicação Técnica: Como montar o código?
1. **`String`**: Tipo usado para **Textos**. Sempre com aspas duplas `" "`.
2. **`int`**: Tipo usado para **Números Inteiros** (tarefas, dias, idades).
3. **Regra de Ouro**: No Java, você não muda o tipo de uma variável depois que ela foi declarada. Se é `int`, sempre será número.

### 🏗️ Como isso constrói nosso Projeto?
Estas serão as **Etiquetas das Tarefas**. Cada tarefa terá um nome (String) e um ID (int) dentro do nosso gerenciador.

**Sua Missão:** Crie uma variável `usuario` do tipo String e sua `pontuacao` do tipo int. Imprima o status conforme o modelo.
""",
        "starter_code": "public class Main {\n    public static void main(String[] args) {\n        String usuario = \"Dono\";\n        int tarefas = 5;\n        System.out.println(\"Usuario: \" + usuario + \" | Tarefas: \" + tarefas);\n    }\n}",
        "expected_output": "Usuario: Dono | Tarefas: 5",
        "xp_reward": 35
    },
    {
        "order": 3,
        "title": "1.3 Validação de Acesso (Boolean)",
        "content": """# Chaves de Segurança Elite

Nosso software profissional terá funções bloqueadas para quem não é Admin. Usamos o tipo `boolean` para permissões.

### 📝 Modelo para Estudo (Copie e Memorize)
```java
boolean acesso_liberado = true;
```

### 🔍 Explicação Técnica: Valores de Verdade
- **`true`**: Verdadeiro.
- **`false`**: Falso.
- No Java, escrevemos tudo em **letras minúsculas** (`true`, não True). Se usar maiúscula, o código não compila.

### 🏗️ Como isso constrói nosso Projeto?
Este é o **Security Module** do seu app. Ele decidirá se o botão "Deletar Tudo" vai aparecer ou se ficará escondido para o usuário comum.

**Sua Missão:** Crie a variável `isAdmin` e defina como `true`. Imprima-a.
""",
        "starter_code": "public class Main {\n    public static void main(String[] args) {\n        boolean isAdmin = true;\n        System.out.println(\"Status Admin: \" + isAdmin);\n    }\n}",
        "expected_output": "Status Admin: true",
        "xp_reward": 35
    },
    {
        "order": 4,
        "title": "2.1 Lógica de Bloqueio (IF)",
        "content": """# O Filtro de Segurança

Agora vamos fazer o app tomar sua primeira decisão profissional usando o `if`.

### 📝 Modelo para Estudo (Copie e Memorize)
```java
if (condicao) {
    // codigo se for verdade
}
```

### 🔍 Explicação Técnica: A Anatomia do IF
1. **`( )` (Parênteses)**: A condição deve estar dentro deles.
2. **`{ }` (Chaves)**: Delimitam o bloco de código. Tudo o que estiver entre `{` e `}` só rodará se o `if` for verdade.
3. No Java, as chaves são **obrigatórias** para manter seu software organizado e evitar falhas de lógica.

### 🏗️ Como isso constrói nosso Projeto?
No **EliteTaskMaster**, o `if` será o nosso **Gerente de Ações**. Ele verificará se o tempo de teste do usuário expirou ou se ele tem a patente necessária para uma tarefa.

**Sua Missão:** Se a variável `assinaturaAtiva` for `true`, imprima: `Acesso Autorizado`.
""",
        "starter_code": "public class Main {\n    public static void main(String[] args) {\n        boolean assinaturaAtiva = true;\n        if (assinaturaAtiva) {\n            System.out.println(\"Acesso Autorizado\");\n        }\n    }\n}",
        "expected_output": "Acesso Autorizado",
        "xp_reward": 45
    },
    {
        "order": 5,
        "title": "2.2 O Sistema de Ranks (Else)",
        "content": """# Tratando o Erro Profissionalmente

Se o acesso do usuário não for autorizado, precisamos de um Plano B. Usamos o `else`.

### 📝 Modelo para Estudo (Copie e Memorize)
```java
if (condicao) {
    ...
} else {
    ...
}
```

### 🔍 Explicação Técnica: Fluxo Alternativo
- O `else` roda apenas quando a condição do `if` entre parênteses falha.
- Ele também usa chaves `{ }` para proteger o código.

### 🏗️ Como isso constrói nosso Projeto?
Este será o **Mecanismo de Login**. Se a senha estiver correta (`if`), logue. Senão (`else`), avise que a senha está errada sem derrubar o app.

**Sua Missão:** Verifique se `xp` é maior que 1000. Se sim, imprima 'Elite'. Senão, imprima 'Iniciante'.
""",
        "starter_code": "public class Main {\n    public static void main(String[] args) {\n        int xp = 1500;\n        if (xp > 1000) {\n            System.out.println(\"Elite\");\n        } else {\n            System.out.println(\"Iniciante\");\n        }\n    }\n}",
        "expected_output": "Elite",
        "xp_reward": 50
    },
    {
        "order": 6,
        "title": "2.3 Carregamento Automático (For Loop)",
        "content": """# Eficiência Máxima

Um software profissional como o nosso precisa carregar centenas de tarefas da nuvem. Para isso, usamos o `for`.

### 📝 Modelo para Estudo (Copie e Memorize)
```java
for (int i = 0; i < 5; i++) {
    ...
}
```

### 🔍 Explicação Técnica: As 3 Partes do For
1. **`int i = 0`**: Onde a contagem começa.
2. **`i < 5`**: A regra de parada (enquanto for menor que 5).
3. **`i++`**: Incremento. Diz para o Java somar +1 à variável `i` a cada volta.

### 🏗️ Como isso constrói nosso Projeto?
No **EliteTaskMaster**, este loop será o nosso **Renderizador de Lista**. Ele percorrerá o banco de dados e desenhará cada tarefa na tela do usuário automaticamente.

**Sua Missão:** Simule o carregamento de 10 ícones. Use o loop for para imprimir de 1 a 10.
""",
        "starter_code": "public class Main {\n    public static void main(String[] args) {\n        for (int i = 1; i <= 10; i++) {\n            System.out.println(\"Carregando: \" + i);\n        }\n    }\n}",
        "expected_output": "Carregando: 10",
        "xp_reward": 60
    }
]
