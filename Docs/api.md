# API Documentation

## GET /health

### Description
Checks whether the backend server is running.

### URL

```
http://127.0.0.1:8000/health
```

### Method

```
GET
```

### Request

No request body is required.

### Response

Successful response:

```json
{
  "status": "ok"
}
```

### Response Fields

| Field | Type | Description |
|---|---|---|
| status | string | Shows that the API is running correctly |

---

# POST /ask

## Description

Sends a question to the AI Research Assistant and receives an answer.

Currently, this endpoint returns a placeholder answer. In the future, it will connect to document search and an AI model to generate real responses.

## URL

```
http://127.0.0.1:8000/ask
```

## Method

```
POST
```

## Request Body

The request must include a JSON object containing a question.

Example:

```json
{
  "question": "What is quantum computing?"
}
```

### Request Fields

| Field | Type | Description |
|---|---|---|
| question | string | The question the user wants the assistant to answer |

---

## Successful Response

Example:

```json
{
  "answer": "This is a placeholder answer for now."
}
```

### Response Fields

| Field | Type | Description |
|---|---|---|
| answer | string | The assistant's response to the user's question |

---

## Error Response

If the question is empty, the API returns an error.

Request:

```json
{
  "question": ""
}
```

Response:

```json
{
  "error": "Question cannot be empty"
}
```