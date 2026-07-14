# Workday Human Capital Management — Structured Functional and Technical Catalog

**Version:** 1.1.0  
**Status:** Conceptual reference catalog  
**Scope:** Workday HCM functional hierarchy aligned with the Global HR Module Intelligence API  
**Updated:** 2026-07-14

> This catalog is a functional and technical reference model. It is not an exported Workday tenant model. Actual availability, names, security domains, API resources, licensed capabilities, country rules and release behavior vary by tenant and configuration.

## 1. Purpose and use

This catalog provides the hierarchy used to classify API entities, metadata, business processes, integrations and governance controls.

It is intended to support:

- functional navigation of the API;
- Swagger/OpenAPI grouping;
- metadata-driven entity classification;
- Workday-to-API mapping;
- security and data-governance analysis;
- integration and lineage documentation.

The hierarchy is authoritative for **classification in this project**, but does not claim to reproduce the complete Workday tenant configuration.

## 2. Hierarchy model

```text
Workday HCM
└── Product Family
    └── Module
        └── Domain
            └── Subdomain
                └── Business Object / Transaction / Business Process
                    └── API Entity or Integration Resource
                        └── Attribute / Reference Data / Metric
```

### 2.1 Allowed element types

`product_family`, `module`, `domain`, `subdomain`, `business_object`, `attribute`, `reference_data`, `transaction`, `business_process`, `configuration`, `security_control`, `integration`, `report`, `metric`, `api_resource`.

### 2.2 Functional modules

```text
Workday HCM
├── Core HCM
├── Talent Management
├── Learning
├── Compensation
├── Benefits
├── Time Tracking and Absence
├── Recruiting
├── Payroll
├── Onboarding and Employee Experience
├── Reporting and Analytics
└── Integrations and Platform
```

The first five modules were present in the original catalog. The remaining modules are added to cover the current API surface and the technical integration context.

## 3. Complete functional hierarchy

### 3.1 Core HCM

```text
Core HCM
├── Worker Data
│   ├── Personal Data
│   ├── Contact Information
│   ├── Employment Data
│   ├── Job Assignment
│   └── Worker History
├── Organization Management
│   ├── Supervisory Organizations
│   ├── Companies
│   ├── Cost Centers
│   ├── Locations
│   ├── Regions
│   └── Organization Processes
├── Job and Position Management
│   ├── Job Architecture
│   ├── Job Profiles
│   ├── Positions
│   └── Staffing Models
├── Staffing Transactions
│   ├── Pre-Hire
│   ├── Hire
│   ├── Change Job
│   ├── Leave and Return
│   └── Termination
├── Business Process Framework
├── Document Management
├── Security
├── Global Compliance
└── Skills Foundation
```

### 3.2 Talent Management

```text
Talent Management
├── Performance Management
├── Goal Management
├── Feedback and Check-Ins
├── Competency Management
├── Talent Review
├── Succession Planning
├── Career and Development
├── Mentoring
├── Talent Marketplace
└── Talent Analytics and Governance
```

### 3.3 Learning

```text
Learning
├── Learning Foundation
├── Learning Content
├── Course Offerings
├── Enrollment and Assignment
├── Learning Campaigns
├── Assessment and Completion
├── External Learning and Integrations
└── Learning Compliance and Analytics
```

### 3.4 Compensation

```text
Compensation
├── Compensation Foundation
├── Compensation Plans
├── Grades and Structures
├── Worker Compensation
├── Compensation Transactions
├── Compensation Review
├── Total Rewards
└── Compensation Governance and Analytics
```

### 3.5 Benefits

```text
Benefits
├── Benefits Foundation
├── Benefit Plans
├── Benefit Programs
├── Eligibility
├── Enrollment Events
├── Dependents and Beneficiaries
├── Benefit Elections
├── Benefit Costs and Deductions
├── Provider Integrations
└── Benefits Compliance and Analytics
```

### 3.6 Time Tracking and Absence

```text
Time Tracking and Absence
├── Time Foundation
│   ├── Time Types
│   ├── Time Entry Rules
│   ├── Time Calculations
│   └── Time Approval
├── Absence Foundation
│   ├── Absence Types
│   ├── Absence Plans
│   ├── Eligibility Rules
│   ├── Accruals and Balances
│   └── Carryover and Proration
├── Absence Requests
├── Leave of Absence
├── Return from Leave
├── Time and Absence Integrations
└── Time and Absence Compliance and Analytics
```

### 3.7 Recruiting

```text
Recruiting
├── Recruiting Foundation
│   ├── Job Requisitions
│   ├── Recruiting Organizations
│   ├── Recruiting Sources
│   └── Candidate Types
├── Candidates
├── Applications
├── Interview Events
├── Offers
├── Candidate Assessments
├── Recruiting Business Processes
├── Onboarding Handoff
└── Recruiting Analytics and Compliance
```

### 3.8 Payroll

```text
Payroll
├── Payroll Foundation
│   ├── Pay Groups
│   ├── Pay Calendars
│   ├── Pay Components
│   └── Payroll Periods
├── Payroll Inputs
├── Payroll Results
├── Payslip Lines
├── Payroll Calculations
├── Payroll Processing
├── Payroll Integrations
└── Payroll Compliance and Reporting
```

### 3.9 Onboarding and Employee Experience

```text
Onboarding and Employee Experience
├── Preboarding
├── Onboarding Tasks
├── New Hire Documents
├── Orientation and Checklists
├── Employee Journeys
├── Employee Communications
└── Offboarding and Exit Experience
```

### 3.10 Reporting and Analytics

```text
Reporting and Analytics
├── Operational Reports
├── Advanced Reports
├── Reports-as-a-Service (RaaS)
├── Dashboards and Scorecards
├── Workforce Metrics
├── Data Quality Metrics
├── Lineage and Audit Reports
└── Semantic and AI Enrichment
```

### 3.11 Integrations and Platform

```text
Integrations and Platform
├── REST APIs
├── SOAP / Workday Web Services
├── Reports-as-a-Service
├── Enterprise Interface Builder (EIB)
├── Core Connectors
├── Workday Studio
├── Workday Extend
├── Orchestrate
├── API Clients and OAuth
├── Monitoring and Reconciliation
└── Integration Security and Limits
```

## 4. Current API entity mapping

The following mapping is the minimum classification required for the 41 API entities. The exact subdomain and Workday resource must be confirmed against the target tenant and API version.

| API entity family | Functional module | Domain or subdomain |
|---|---|---|
| `workers` | Core HCM | Worker Data / Employment Data |
| `companies`, `cost_centers`, `locations`, `supervisory_organizations` | Core HCM | Organization Management |
| `job_families`, `job_profiles`, `positions` | Core HCM | Job and Position Management |
| `absence_plans`, `absence_requests` | Time Tracking and Absence | Absence Foundation / Absence Requests |
| `candidates`, `job_requisitions`, `applications`, `interview_events`, `offers` | Recruiting | Candidate and Recruiting Process Management |
| `benefit_plans`, `benefit_enrollments` | Benefits | Benefit Plans / Benefit Elections |
| `compensation_grades`, `compensation_plans`, `worker_compensation` | Compensation | Grades, Plans and Worker Compensation |
| `pay_groups`, `payroll_results`, `payslip_lines` | Payroll | Payroll Foundation / Payroll Results |
| `learning_courses`, `learning_enrollments` | Learning | Learning Content / Enrollment |
| `goals`, `performance_reviews`, `talent_reviews` | Talent Management | Goals, Performance and Talent Review |
| `personal_development_plans` | Talent Management | Career and Development |
| `succession_candidates`, `succession_pools` | Talent Management | Succession Planning |
| `skills`, `worker_skills`, `skill_assessments` | Core HCM / Talent Management | Skills Foundation / Competency Management |
| `business_process_events`, `validation_report`, `lineage_report` | Reporting and Analytics / Integrations | Process, Validation and Lineage Governance |

## 5. Integrated metadata contract

Each API entity should carry at least the following classification and technical metadata:

```json
{
  "id": "GHR_WORKERS",
  "source_table": "workers",
  "display_name": "Workers",
  "product_family": "Workday HCM",
  "module": "Core HCM",
  "domain": "Worker Data",
  "subdomain": "Employment Data",
  "business_object": "Worker",
  "element_type": "api_resource",
  "functional_path": "Workday HCM/Core HCM/Worker Data/Employment Data/Worker",
  "primary_key": "worker_id",
  "effective_dated": true,
  "system_of_record": "Workday",
  "workday_service": "Staffing or Human Resources",
  "workday_rest_resource": "workers",
  "workday_soap_service": "Human_Resources",
  "api_styles": ["REST", "SOAP", "RaaS", "EIB"],
  "api_version": null,
  "supported_operations": ["GET"],
  "business_processes": ["Hire", "Change Job", "Terminate"],
  "security_model": "domain_and_business_process",
  "security_domains": [],
  "contains_pii": true,
  "tenant_variability": "high",
  "country_variability": "high",
  "release_dependency": true,
  "documentation_url": null,
  "status": "reference"
}
```

## 6. API, integration and operational metadata

The catalog must distinguish functional classification from implementation details:

| Metadata area | Required fields |
|---|---|
| API identity | service, resource, version, operation, endpoint pattern |
| Authentication | API client, OAuth grant, scopes, credential owner |
| Authorization | security domains, business-process policies, population scope |
| Integration | direction, protocol, frequency, payload, mapping, reconciliation |
| Reliability | retry policy, idempotency, timeout, pagination, backoff |
| Operations | owner, SLA, alert, error ownership, runbook |
| Data governance | classification, PII, retention, masking, audit evidence |
| Tenant variation | country, tenant, release, license and configuration dependencies |
| Lifecycle | status, version, deprecation date, replacement resource |

Workday APIs and integration interfaces are versioned and may have service-specific behavior. Workday documents REST, SOAP, WWS, RaaS and other interfaces separately; a functional object must therefore not be assumed to have the same contract across every interface.

## 7. Cross-module relationships

| Source | Relationship | Target |
|---|---|---|
| Candidate | becomes | Worker |
| Job Requisition | produces | Application |
| Application | produces | Offer |
| Offer | triggers | Hire / Onboarding |
| Worker | occupies | Position |
| Position | uses | Job Profile |
| Worker | belongs to | Supervisory Organization |
| Worker | submits | Absence Request |
| Absence Plan | determines | Absence Accrual / Balance |
| Worker attributes | determine eligibility for | Benefit Plan |
| Benefit Election | produces | Payroll Deduction / Provider Enrollment |
| Worker | receives | Payroll Result / Payslip Line |
| Job Profile | requires | Skill / Competency |
| Skill Gap | recommends | Learning Content |
| Learning Completion | evidences | Worker Skill / Development |
| Performance Rating | informs, but does not automatically determine | Merit / Bonus Guidelines |
| Hire, Transfer, Leave, Termination | trigger | Business Process Event |

## 8. Governance rules

1. `element_type` defines what an element is; `type` and `format` define its representation.
2. Requiredness is contextual by country, worker type, process, staffing model or configuration.
3. Workday IDs, reference IDs and external integration IDs must be represented as distinct identifier types.
4. Effective-dated objects must preserve effective dates and transaction timestamps separately.
5. PII, compensation, benefits and restricted talent data require security-domain and population mapping.
6. AI-derived skills or recommendations require source, confidence, validation status and human override.
7. Every metric requires grain, formula, denominator, exclusions, refresh frequency and owner.
8. Every integration requires reconciliation, retry, error ownership and lineage.
9. A catalog classification must not be interpreted as proof that an API resource is licensed or enabled in a tenant.
10. A business-process API request may create an event requiring approval instead of immediately changing the final business object.

## 9. Recommended implementation sequence

1. Preserve this functional catalog as the classification reference.
2. Add `module`, `domain`, `subdomain`, `business_object` and `functional_path` to the API metadata model.
3. Map all 41 API entities and record unresolved mappings as `classification_status: pending`.
4. Add Workday service/resource/version fields only when confirmed by official documentation or tenant evidence.
5. Generate Swagger tags from the functional path or module/domain combination.
6. Validate the generated OpenAPI document and entity coverage.
7. Keep tenant-specific mappings in a separate implementation profile.

## 10. Scope and source disclaimer

This document is a project-owned conceptual catalog. It should not be treated as a copy of Workday proprietary tenant metadata, a substitute for the Workday API Explorer, or a guarantee of API availability. The official Workday Developer documentation and the target tenant remain authoritative for API names, versions, permissions, security domains and supported operations.