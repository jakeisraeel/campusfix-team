# Brian Gathungu

## My component
Facilities Management and Maintenance Workflow.

## What it does
Supports facilities management, technician assignment and maintenance progress tracking.

## Requirements it satisfies
- Supports facilities manager activities.
- Tracks maintenance status history.
- Supports urgency and priority management.
- Supports fault photo records.

## Classes and modules involved
- FacilitiesManager
- Technician
- MaintenanceHistory

## Interfaces I offer
- Manage technician assignments.
- Track maintenance history.
- Record maintenance updates.

## Interfaces I rely on
- Maintenance request records.
- User accounts.
- Photo storage.

## Design decisions and costs
Separates facilities management from request reporting to improve responsibility and traceability. This requires additional integration.
