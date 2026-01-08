# BackendProject – FastAPI REST Service

## 📌 Problem Understanding & Assumptions

### Interpretation
This project implements a **robust REST API service** using **FastAPI** and **PostgreSQL** that demonstrates:
- Full CRUD operations (exactly four endpoints)
- Persistent state management via a relational database
- Integration with an external API
- Strict request/response validation
- Automated testing

The service acts as a **bridge between a local PostgreSQL database and an external API**, ensuring clean architecture and resilience.

### Use Case
**External Data–Enriched Resource Management API**

The API manages resources stored in PostgreSQL.  
At least one endpoint fetches or enriches data using an **external API** before persisting or returning results.

### Assumptions (Mandatory)
- Authentication and authorization are **out of scope**.
- External API availability is not guaranteed; failures are expected and handled gracefully.
- PostgreSQL is available locally or via Docker.
- Environment variables are managed via `.env` (see `.env.example`).
- The API is single-tenant; multi-user concurrency is not explicitly handled.
- Only four REST endpoints are exposed as per assessment constraints.

---

## 🏗 Design Decisions

### Database Schema
- SQLAlchemy ORM models
- Auto-indexed primary keys
- Unique constraints where applicable
- Created/updated timestamps for traceability

### Project Structure
Layered architecture for maintainability and testability:

```
app/
├── api/            # Route definitions
├── core/           # App configuration & settings
├── db/             # Database engine & sessions
├── models/         # ORM models
├── schemas/        # Pydantic request/response models
├── services/       # Business logic & external API clients
├── tests/          # Unit & integration tests
├── main.py         # FastAPI entry point
```

### Validation Logic
- Pydantic schemas for all inputs and outputs
- Custom field validation for business rules
- Database constraints as a final safeguard

### External API Design
- External API logic isolated in the `services/` layer
- Explicit timeouts configured
- Failures handled without corrupting database state
- Errors mapped to appropriate HTTP responses

---

## 🔄 Solution Approach (Data Flow)

1. Client sends request to FastAPI endpoint
2. Request validated using Pydantic
3. Service layer executes business logic
4. External API called when required
5. Data persisted to PostgreSQL
6. Response returned with correct HTTP status code

---

## 🚨 Error Handling Strategy

- Global exception handlers for:
  - Database connection errors
  - External API timeouts or failures
  - Validation errors
- Consistent JSON error responses
- HTTP status codes:
  - `201 Created`
  - `200 OK`
  - `404 Not Found`
  - `422 Unprocessable Entity`
  - `500 Internal Server Error`

---

## ▶️ How to Run the Project

### 1️⃣ Clone the Repository
```
git clone <repository-url>
cd app 
```
### 2️⃣ Setup Virtual Environment
```bash
python -m venv project_venv
project_venv\Scripts\activate
pip install -r requirements.txt
```

### 3️⃣ Environment Variables
Create a `.env` file using the provided template:

**.env.example**
```env
DATABASE_URL=postgresql://user:password@localhost:5432/dbname
EXTERNAL_API_KEY=your_external_api_key
```

### 4️⃣ Run the Application
```bash
uvicorn main:app --reload
```

Swagger UI:
```
http://127.0.0.1:8000/docs
```

---

## 📡 API Endpoints (Exactly Four)

| Method | Endpoint | Description |
|------|---------|-------------|
| POST | `/resource` | Create a resource |
| GET | `/resource/{id}` | Retrieve a resource |
| PUT | `/resource/{id}` | Update a resource |
| DELETE | `/resource/{id}` | Delete a resource |

---

## 📬 Example API Calls

### Create Resource
```bash
curl -X POST http://127.0.0.1:8000/resource \
  -H "Content-Type: application/json" \
  -d '{"name": "example"}'
```

### Get Resource
```bash
curl http://127.0.0.1:8000/resource/1
```

### Update Resource
```bash
curl -X PUT http://127.0.0.1:8000/resource/1 \
  -H "Content-Type: application/json" \
  -d '{"name": "updated"}'
```

### Delete Resource
```bash
curl -X DELETE http://127.0.0.1:8000/resource/1
```

---

## 🧪 Testing

### Test Suite
- **Unit Tests**: Service and utility logic
- **Integration Tests**: API endpoints using FastAPI TestClient
- External APIs are **mocked**
- Database interactions tested in isolation

### Run Tests
```bash
pytest
```

---

## 🎯 Key Highlights

- Clean, layered architecture
- Strict validation and error handling
- External API resilience
- Fully tested REST API
- Assessment-compliant design

---

## 📄 License
Provided as part of a technical assessment.
