# Stanley Hervertz

## My component
Maintenance Request Lifecycle.

## What it does
Supports request prioritisation, assignment, tracking and resolution.

## Requirements it satisfies
- Prioritises reported facility problems.
- Assigns maintenance personnel.
- Tracks repair progress.
- Supports request closure.

## Classes and modules involved
- RequestLifecycle
- PriorityManager
- AssignmentManager

## Interfaces I offer
- Prioritise requests.
- Assign technicians.
- Resolve and close requests.

## Interfaces I rely on
- Maintenance request records.
- Technician information.
- Database storage.

## Design decisions and costs
Uses separate lifecycle operations to improve maintainability and traceability. This requires coordination with request management.
