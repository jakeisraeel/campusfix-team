# Lynn

## My component
Application Structure and Reporting.

## What it does
Provides the application foundation and supports maintenance reporting and notifications.

## Requirements it satisfies
- Provides a structured web application.
- Supports reporting.
- Supports notifications.

## Classes and modules involved
- Application
- ReportService
- NotificationService

## Interfaces I offer
- Generate reports.
- Send notifications.
- Provide application endpoints.

## Interfaces I rely on
- Maintenance request data.
- User information.
- Application services.

## Design decisions and costs
Uses Flask and separated services for maintainability. Additional service interfaces require integration.
