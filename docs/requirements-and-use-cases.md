# CampusFix Requirements and Use Cases

## 1. System Purpose

CampusFix is a facilities maintenance management system that enables students and staff to report facility problems and allows facilities managers and technicians to manage their resolution.

## 2. System Scope

The system supports:
- Reporting facility problems.
- Recording and tracking maintenance requests.
- Reviewing and prioritising requests.
- Assigning technicians.
- Updating repair progress.
- Recording maintenance history.
- Resolving and closing requests.
- Managing notifications and reports.
- Attaching photographs of faults.

## 3. Stakeholders

- Students
- Lecturers and staff
- Facilities managers
- Maintenance technicians
- System administrators
- University management

## 4. Functional Requirements

| ID | Requirement |
|---|---|
| FR01 | Users shall submit maintenance requests. |
| FR02 | The system shall record request details and timestamps. |
| FR03 | Users shall view request status. |
| FR04 | Facilities managers shall review requests. |
| FR05 | The system shall support request prioritisation. |
| FR06 | Managers shall assign technicians. |
| FR07 | Technicians shall update repair progress. |
| FR08 | The system shall record status history. |
| FR09 | The system shall support request resolution and closure. |
| FR10 | The system shall support notifications and reports. |
| FR11 | Users shall be able to attach fault photographs. |

## 5. Non-Functional Requirements

- Usability: The interface should be simple to understand.
- Security: Access should be controlled by user roles.
- Performance: Common operations should respond promptly.
- Reliability: Maintenance records should be preserved.
- Maintainability: The application should use modular components.
- Data integrity: Requests should maintain consistent records.

## 6. Use Case 1: Report Facility Problem

**Primary actor:** Student or staff member.

**Precondition:** User can access the application.

**Main flow:**
1. User opens the reporting interface.
2. User enters the problem description.
3. User enters the facility location.
4. User optionally attaches a photograph.
5. User submits the request.
6. System validates the information.
7. System saves the request.
8. System returns a reference number.

**Alternative flows:**
- Missing information: System requests correction.
- Submission failure: System displays an error.
- Duplicate report: System warns the user and requests confirmation.

**Postcondition:** A valid maintenance request is recorded.

## 7. Use Case 2: Assign Maintenance Technician

**Primary actor:** Facilities Manager.

**Precondition:** A maintenance request exists.

**Main flow:**
1. Manager opens pending requests.
2. Manager reviews request details.
3. Manager selects a technician.
4. System checks technician availability.
5. System records the assignment.
6. Technician receives an assignment notification.

**Alternative flows:**
- Technician unavailable: Manager selects another technician.
- Request incomplete: Manager requests additional information.

**Postcondition:** The request is assigned or flagged for further review.

## 8. Use Case 3: Update Maintenance Status

**Primary actor:** Technician.

**Main flow:**
1. Technician opens an assigned request.
2. Technician reviews the fault.
3. Technician updates repair progress.
4. System records the status change.
5. System notifies the relevant user.

**Alternative flow:** If the repair cannot be completed, the technician records the reason and leaves the request open.

## 9. Use Case 4: Resolve and Close Request

**Primary actor:** Technician and Facilities Manager.

**Main flow:**
1. Technician completes the repair.
2. Technician records the resolution.
3. Manager reviews the completed work.
4. Manager approves closure.
5. System records the closure.

**Alternative flow:** If the repair is unsatisfactory, the manager returns the request for further work.

