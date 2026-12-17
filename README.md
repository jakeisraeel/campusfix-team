# Campus Fix Masters

**Course:** ICS 2314 – Software Engineering  
**Project:** CampusFix  
**Development Model:** Incremental Development  
**Architecture:** Three-Tier Layered Architecture

## Team Members

| Member | Responsibility |
|---|---|
| Jacob Chomba | Project integration and request management |
| Stanley Hervertz | Request lifecycle and documentation |
| Lynn | Application structure and reporting |
| Brian Gathungu | Facilities management and maintenance workflow |

## Project Overview

CampusFix is a facilities maintenance management system that allows students and staff to report facility problems. Administrators and technicians can review, prioritise, assign and resolve maintenance requests.

## Development Model

The team selected Incremental Development. The system will be developed in manageable increments.

1. User authentication and fault reporting.
2. Request viewing, categorisation and prioritisation.
3. Technician assignment and repair status updates.
4. Notifications, reporting and request closure.

## Architecture

Three-Tier Layered Architecture:

- Presentation Layer: User interface.
- Application Layer: Authentication, request management, prioritisation, assignment and notifications.
- Data Layer: Database and fault photo storage.

## Technology Stack

- Python
- Flask
- SQLite
- Pytest
- Git and GitHub
- GitHub Actions

## Running and Testing

Install dependencies:

`pip install -r requirements.txt`

Run application:

`python -m flask --app app run`

Run tests:

`python -m pytest`

## Health Endpoint

`GET /health`

Expected response: HTTP 200, status `OK`, version `0.1.0`.

## Deployment

Live URL: Pending.

## Repository

https://github.com/jakeisraeel/campusfix-team.git
