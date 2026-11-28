# Poll Service

## Overview
Poll Service is a REST API built with **FastAPI** and **MySQL**. It manages poll questions, user answers, and poll statistics as part of the Poll System backend project.

## Technologies
- Python
- FastAPI
- SQLAlchemy
- MySQL
- Docker
- HTTPX

## Features
- Create, retrieve, update, and delete poll questions
- Each question contains exactly four options
- Submit answers to questions
- Prevent users from answering the same question more than once
- Update existing answers
- Retrieve answers by user
- Delete answers when a user is deleted
- Generate poll statistics
- Verify user registration through communication with User Service

## Project Structure

```text
PollService/
├── controllers/
├── database/
├── models/
├── repositories/
├── schemas/
├── services/
├── main.py
├── requirements.txt
├── Dockerfile
└── .gitignore
```

## API

Base URL: `http://localhost:8001`

### Questions

| Method | Endpoint | Description |
|---|---|---|
| POST | `/questions/` | Create a question |
| GET | `/questions/` | Retrieve questions |
| GET | `/questions/{question_id}` | Retrieve a question |
| PUT | `/questions/{question_id}` | Update a question |
| DELETE | `/questions/{question_id}` | Delete a question |

### Answers

| Method | Endpoint | Description |
|---|---|---|
| POST | `/answers/` | Submit an answer |
| GET | `/answers/user/{user_id}` | Retrieve a user's answers |
| PUT | `/answers/{answer_id}` | Update an answer |
| DELETE | `/answers/{answer_id}` | Delete an answer |
| DELETE | `/answers/user/{user_id}` | Delete all answers belonging to a user |

### Statistics

| Method | Endpoint | Description |
|---|---|---|
| GET | `/statistics/question/{id}/options` | Answers distribution by option |
| GET | `/statistics/question/{id}/total` | Total answers for a question |
| GET | `/statistics/user/{id}/answers` | User answers |
| GET | `/statistics/user/{id}/total-questions` | Number of questions answered by a user |
| GET | `/statistics/questions` | General question statistics |

## Inter-Service Communication

Poll Service communicates with User Service through HTTP requests.

Before accepting an answer, Poll Service verifies that the user exists and is registered.

When a user is deleted, User Service requests Poll Service to delete all answers associated with that user.

The services communicate through the Docker Compose network.

## Database
Poll Service uses its own dedicated MySQL database, separate from User Service.

Database connection settings are provided through environment variables and should not be committed to GitHub.

## Running with Docker
The service is designed to run as part of the Poll System Docker Compose environment.

From the central `Poll_System` directory:

```bash
docker compose up -d --build poll_service
```

## Testing
API endpoints can be tested using Postman.

## Related Service
[User Service](https://github.com/DanaYahav/User-service)
