<p align="center">
  <img src="./logos/Isolated_logo.png" alt="AutOmation Logo" width="280"/>
</p>

<p align="center">
  A cognitive-aware productivity and organization tool designed to reduce mental load while improving structure, focus, and time management.
</p>

---

## Overview

AutOmation is an organization system built to support productivity without ignoring cognitive capacity.

Unlike traditional productivity tools that focus purely on output, AutOmation aims to balance:

* **Task completion**
* **Time estimation**
* **Cognitive load management**
* **Working hour planning**
* **Category-based organization**

The goal is to create a system that helps users stay productive while maintaining sustainable mental effort.

---

## Core Features

### Task Management

* Create, edit, and organize tasks
* Deadlines and time estimation
* Category-based grouping
* Progress tracking

### Cognitive Load Tracking

Each task can carry a cognitive weight to better estimate mental effort.

This enables:

* better daily planning
* overload prevention
* realistic scheduling

### Working Hours Scheduling

Define your weekly working hours with:

* interactive time sliders
* manual time input
* weekly persistence
* backend synchronization

### Adaptive Planning (Planned)

Future scheduling can adapt based on:

* available time
* task urgency
* estimated mental load

---

## Tech Stack

### Frontend

* React
* TypeScript
* React Query
* CSS

### Backend

* FastAPI
* SQLAlchemy
* Pydantic

### Database

* SQLite

---

## Project Structure

```text
frontend/
├── components/
├── pages/
├── shared/
│   ├── api/
│   ├── types/
│   └── query/

backend/
├── api/
├── models/
├── schemas/
├── services/
└── database/
```

---

## Installation
### Frontend

```bash
cd frontend
npm install
npm run dev
```

### Backend

```bash
cd backend
uvicorn main:app --reload
```

---

## Roadmap

* [x] Task CRUD
* [x] Category system
* [x] Working hours scheduling
* [ ] Weekly planner
* [ ] Automatic task scheduling
* [ ] Cognitive load balancing
* [ ] Smart prioritization
* [ ] Calendar integration
* [ ] Notifications
* [ ] Analytics

---

## Vision

AutOmation is built around the idea that productivity should not only optimize output, but also preserve mental energy.

The long-term goal is to create an intelligent system that helps users plan realistically, sustainably, and with awareness of their cognitive limits.

---

## License

This project is currently private and under active development.
