# Phase 2 Web Application Architecture

## Overview
This project implements a modern web-based todo application with a clear separation between backend services and frontend UI.

## Tech Stack
- **Backend**: Python with FastAPI framework
- **Frontend**: Next.js with TypeScript
- **Database**: SQLite (for development) / PostgreSQL (for production)

## Directory Structure
```
phase-2-web/
├── backend/                 # Python FastAPI backend
│   ├── main.py             # Main application entry point
│   ├── models/             # Data models
│   │   ├── __init__.py
│   │   └── todo.py         # Todo model definition
│   ├── schemas/            # Pydantic schemas
│   │   ├── __init__.py
│   │   └── todo.py         # Request/response schemas
│   ├── api/                # API routes
│   │   ├── __init__.py
│   │   └── v1/             # API version 1
│   │       ├── __init__.py
│   │       └── routes.py   # Route definitions
│   ├── database/           # Database configuration
│   │   ├── __init__.py
│   │   └── database.py     # Database connection setup
│   ├── config.py           # Configuration settings
│   ├── requirements.txt    # Python dependencies
│   ├── Dockerfile          # Container configuration
│   └── README.md           # Backend documentation
├── frontend/               # Next.js frontend
│   ├── app/                # Next.js 13+ app router
│   │   ├── globals.css     # Global styles
│   │   ├── layout.tsx      # Root layout
│   │   ├── page.tsx        # Home page
│   │   └── api/            # API routes (if needed)
│   ├── components/         # Reusable components
│   │   └── todos/          # Todo-specific components
│   ├── lib/                # Utility functions
│   │   └── api.ts          # API client utilities
│   ├── public/             # Static assets
│   ├── package.json        # Node.js dependencies
│   ├── next.config.js      # Next.js configuration
│   ├── tsconfig.json       # TypeScript configuration
│   ├── tailwind.config.js  # Tailwind CSS configuration
│   ├── postcss.config.js   # PostCSS configuration
│   ├── Dockerfile          # Container configuration
│   └── README.md           # Frontend documentation
├── docker-compose.yml      # Multi-container orchestration
├── README.md              # Project overview
└── ARCHITECTURE.md        # This document
```

## API Design
The backend exposes RESTful endpoints under `/api/v1/`:
- `GET /api/v1/todos` - Retrieve all todos
- `POST /api/v1/todos` - Create a new todo
- `GET /api/v1/todos/{id}` - Retrieve a specific todo
- `PUT /api/v1/todos/{id}` - Update a specific todo
- `DELETE /api/v1/todos/{id}` - Delete a specific todo

## Development Workflow
1. Start backend: `cd backend && uvicorn main:app --reload`
2. Start frontend: `cd frontend && npm run dev`
3. Access application at `http://localhost:3000`

## Deployment
Both services are containerized and can be deployed separately or together using Docker Compose.
