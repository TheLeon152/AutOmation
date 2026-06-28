# Backend Notes and Planning
## Usecases
### Categories
- add
- remove
- get

### Tasks
- add
- remove
- get
- patch

### Meetings
- add
- remove
- get
- patch

### Working Hours
- add
- get
- patch

### Focus Blocks
- calculate
- refresh


BESSER: SIEHE CHAT-GPT



app/
│
├── config/            # Settings, env, DB setup
│   ├── settings.py
│   ├── database.py
│
├── domain/            # Reine Businesslogik
│   ├── entities/
│   │   ├── task.py
│   │   ├── meeting.py
│   │   ├── availability.py
│   │
│   ├── value_objects/
│   │   ├── time_range.py
│   │   ├── priority.py
│   │
│   ├── repositories/  # Repository Interfaces (ABC: only the abstract one)
│   │   ├── task_repository.py
│   │   ├── meeting_repository.py
│
├── application/       # Use Cases / Services
│   ├── services/
│   │   ├── task_service.py
│   │   ├── scheduling_service.py
│   │   ├── optimizer.py
│
├── infrastructure/    # Technische Implementierungen
│   ├── persistence/
│   │   ├── models/    # SQLAlchemy Models
│   │   ├── repositories/   # Concrete implementations of the ABC repo interfaces inside of domain
│   │   │   ├── sql_task_repository.py
│   │   │   ├── sql_meeting_repository.py
│
├── api/               # HTTP Layer
│   ├── routes/
│   │   ├── tasks.py
│   │   ├── meetings.py
│   │
│   ├── controllers/
│   │   ├── task_controller.py
│   │   ├── meeting_controller.py
│   │
│   ├── schemas/       # Pydantic Schemas
│   │   ├── task.py
│   │   ├── meeting.py
│   │
│   ├── middleware/
│   │   ├── error_handler.py
│   │   ├── auth.py
│
├── shared/
│   ├── exceptions.py
│   ├── utils.py
│   ├── constants.py
│
├── tests/
│
└── main.py