# CampusFix Design Decisions

## Decision 1: Development Model
**Selected:** Incremental Development.

**Alternative:** Waterfall Development.

**Reason:** The team can build, test and deliver the system in manageable increments.

**Trade-off:** Requires continuous coordination and integration.

## Decision 2: Architecture
**Selected:** Three-Tier Layered Architecture.

**Alternative:** Monolithic Architecture.

**Reason:** Separates presentation, application logic and data management, improving maintainability.

**Trade-off:** Requires clearly defined interfaces between layers.

## Decision 3: Technology Stack
**Selected:** Python, Flask, SQLite and Pytest.

**Alternative:** Other web frameworks and relational databases.

**Reason:** Lightweight and suitable for a semester prototype.

**Trade-off:** SQLite has limitations for high-concurrency production systems.

## Decision 4: Version Control and Testing
**Selected:** GitHub, GitHub Actions and automated tests.

**Alternative:** Manual integration and testing.

**Reason:** Supports collaboration, code reviews and automated quality checks.

**Trade-off:** Requires correct workflow configuration.
