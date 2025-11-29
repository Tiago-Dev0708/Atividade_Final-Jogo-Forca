# Jogo da Forca via API

Atividade Final - Mini Jogo via API
Disciplina: Desenvolvimento Rápido
Aluno: Tiago de Jesus Oliveira

## Descrição

Este projeto implementa o **Jogo da Forca** como uma API RESTful. O jogo permite criar jogadores, iniciar partidas, fazer palpites de letras e consultar o placar.

## Tecnologias Utilizadas

- **Python 3.8+**
- **FastAPI**: Framework web moderno e rápido para construção de APIs.
- **Uvicorn**: Servidor ASGI para rodar a aplicação.
- **Pydantic**: Validação de dados e configurações.

## Instalação e Execução

1. **Clone o repositório** (ou baixe a pasta do projeto):

   ```bash
   # Exemplo
   git clone <URL_DO_REPOSITORIO>
   cd Atividade-Jogo-Via-API
   ```
2. **Instale as dependências**:
   Recomenda-se criar um ambiente virtual (venv) antes.

   ```bash
   pip install -r requirements.txt
   ```
3. **Execute a aplicação**:

   ```bash
   uvicorn main:app --reload
   ```

   O servidor iniciará em `http://127.0.0.1:8000`.

## Documentação Interativa

O FastAPI fornece documentação automática (Swagger UI). Com a aplicação rodando, acesse:

- **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## Exemplos de Uso (Endpoints)

Você pode usar ferramentas como Postman, Insomnia ou cURL.

### 1. Criar Jogador

**POST** `/players`

```json
{
  "name": "Maria"
}
```

**Resposta:**

```json
{
  "player_id": 1,
  "name": "Maria"
}
```

### 2. Iniciar Jogo

**POST** `/hangman/start`

```json
{
  "player_id": 1
}
```

**Resposta:**

```json
{
  "game_id": 1,
  "masked_word": "_ _ _ _ _",
  "attempts_left": 6,
  "status": "IN_PROGRESS"
}
```

### 3. Adivinhar Letra ou Palavra Completa

**POST** `/hangman/guess`

```json
{
  "game_id": 1,
  "letter": "A",
  "word": "string"
}
```

**Resposta:**

```json
{
  "game_id": 1,
  "masked_word": "_ A _ _ A",
  "attempts_left": 6,
  "hit": true,
  "status": "IN_PROGRESS",
  "message": "Hit! 'A' is in the word."
}
```

### 4. Consultar Status do Jogo

**GET** `/hangman/status/1`

**Resposta:**

```json
{
  "game_id": 1,
  "masked_word": "_ A _ _ A",
  "attempts_left": 6,
  "status": "IN_PROGRESS",
  "guessed_letters": ["A"]
}
```

### 5. Ver Placar

**GET** `/hangman/scoreboard`

**Resposta:**

```json
[
  {
    "player_name": "Maria",
    "wins": 0,
    "losses": 0,
    "total_games": 1
  }
]
```

## Notas de Implementação

- **Persistência**: Os dados são armazenados em memória (dicionários Python). Se o servidor for reiniciado, os dados serão perdidos.
- **Regras**:
  - 6 tentativas (erros) permitidos.
  - Palavras são escolhidas aleatoriamente de uma lista pré-definida.
  - Não diferencia maiúsculas de minúsculas.
