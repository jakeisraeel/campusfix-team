# Jacob Chomba

## My component
Maintenance Request Management and Project Integration.

## What it does
Handles the creation, tracking and management of maintenance requests.

## Requirements it satisfies
- Allows users to report facility problems.
- Records maintenance requests.
- Supports request tracking and status updates.

## Classes and modules involved
- MaintenanceRequest
- RequestController
- RequestService

## Interfaces I offer
- Create maintenance request.
- Retrieve request details.
- Update request status.

## Interfaces I rely on
- User authentication.
- Database storage.
- Notification service.

## Design decisions and costs
Uses the application service layer to separate request logic from presentation and database operations. This improves maintainability but requires clear interfaces.
