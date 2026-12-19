# Team Roles and Development Governance

**Project:** Personal Website  
**Repository:** [hashemiamir480-boop/personal-website](https://github.com/hashemiamir480-boop/personal-website)  
**Status:** Official project team structure  
**Effective date:** 2026-12-19

This document defines the project's team roles, authority boundaries, review independence, and standard development workflow. It is the authoritative reference for team responsibilities. The project-wide technical goals and product constraints remain defined in [MASTER_PLAN.md](MASTER_PLAN.md).

## 1. Team structure

The project uses three distinct responsibility areas:

| Member | Role | Primary responsibility |
|---|---|---|
| **SMITH** | Project Manager | Defines and prioritizes work, owns project direction, and makes final acceptance decisions. |
| **ELLIOT** | Lead Developer | Analyzes and implements approved work, performs developer-level tests, and reports implementation evidence. |
| **JONAS** | QA Supervisor | Independently validates delivered work, records evidence and defects, and rechecks corrections. |

### SMITH — Project Manager

Smith is the primary project-management authority and is responsible for:

- Managing the project direction, objectives, scope, and priorities.
- Defining missions, requirements, and acceptance criteria.
- Setting expected architecture, technical standards, and delivery constraints.
- Managing the development schedule and project documentation.
- Reviewing implementation and independent QA reports.
- Deciding whether a deliverable is accepted, rejected, or returned for further work.

Smith owns the final project-level acceptance decision.

### ELLIOT — Lead Developer

Elliot is responsible for technical execution:

- Analyzing assigned missions and identifying implementation requirements.
- Designing and implementing approved technical solutions, including frontend and backend work where applicable.
- Following the approved architecture, standards, scope, and factual-content constraints.
- Creating a dedicated branch and Pull Request for each scoped change.
- Writing and running relevant developer tests and fixing implementation defects.
- Reviewing code compatibility and documenting technical changes.
- Reporting exactly what changed, what was tested, the actual results, and any environment limitations.

Elliot's own checks are developer verification. They do not constitute independent QA approval and cannot replace Jonas's review.

### JONAS — QA Supervisor

Jonas provides independent quality oversight, preferably in a separate conversation and independently of Elliot's narrative:

- Reviewing the actual changed files, code, commits, and Pull Request diff.
- Checking conformance with the mission, acceptance criteria, and project standards.
- Running or inspecting evidence from relevant structural, functional, and automated tests.
- Reviewing responsive behavior, browser compatibility, accessibility, SEO, security, and regression risks as applicable.
- Identifying defects, risks, missing evidence, and environment limitations.
- Producing a QA report that distinguishes passed, failed, blocked, and not-tested items.
- Rechecking fixes and recording whether each finding is resolved.

Jonas must not treat Elliot's claims as proof. Findings should be based on independently inspected artifacts or reproducible test evidence. If a test cannot be run, Jonas must state that limitation rather than infer success.

## 2. Chain of responsibility

The required authority flow is:

**SMITH → ELLIOT → JONAS → SMITH**

- Smith defines and authorizes the work.
- Elliot implements the authorized scope.
- Jonas independently assesses the resulting implementation.
- Smith reviews the implementation and QA evidence and makes the final acceptance decision.

The roles are complementary, not interchangeable. Elliot does not issue the independent QA verdict; Jonas does not silently expand the approved product scope; and the final acceptance decision remains with Smith.

## 3. Standard development workflow

1. **Mission definition — Smith:** Define the objective, scope, constraints, priorities, and acceptance criteria.
2. **Analysis and implementation — Elliot:** Inspect the repository, analyze the task, and implement only the authorized changes.
3. **Branch and Pull Request — Elliot:** Use a dedicated branch and open a focused Pull Request against the intended base branch.
4. **Developer report — Elliot:** Provide changed-file and commit details, tests actually executed and their results, and known limitations.
5. **Independent QA — Jonas:** Inspect the real diff and relevant artifacts; run or independently verify applicable checks; report findings with evidence.
6. **Corrections — Elliot:** Address QA findings in the same task branch and update the implementation report.
7. **QA recheck — Jonas:** Recheck each correction and update the QA disposition.
8. **Final decision — Smith:** Review both reports and decide whether to accept, reject, or request further work.

A task is not considered accepted solely because the implementation is complete, the Pull Request is open, or developer tests pass.

## 4. Mandatory controls

### Pull Request and merge authority

- No team member may merge a Pull Request without Smith's explicit authorization.
- Opening, updating, reviewing, approving, or commenting on a Pull Request does not grant merge permission.
- A Pull Request must remain unmerged while awaiting Smith's decision.

### Evidence and truthful reporting

- A test may be reported as passed only after it has actually been executed and its result inspected.
- Distinguish automated checks, source inspection, manual testing, and production verification.
- Clearly report tests that are unavailable, blocked, skipped, or not applicable.
- Do not claim browser, device, accessibility-tool, Lighthouse, deployment, or production verification unless it was actually performed.
- QA findings should identify the artifact or test, observed result, impact, and required correction where applicable.

### Scope and user-data protection

- Do not change personal, résumé, credential, employment, contact, or other user-provided facts without explicit confirmation.
- Do not expand a mission's scope without Smith's authorization.
- Preserve existing project history and decision records; do not remove or rewrite historical information without a clear reason and authorization.
- Record material implementation decisions and changes in project documentation.

## 5. Reporting expectations

### Elliot's implementation report

At minimum, include:

- Mission and branch name.
- Pull Request link and current state.
- Files changed and concise change summary.
- Commit identifiers.
- Tests actually run, exact outcomes, and relevant CI links.
- Tests not run and why.
- Scope deviations, risks, and remaining work.

### Jonas's independent QA report

At minimum, include:

- Pull Request and commit reviewed.
- Scope and acceptance criteria checked.
- Files and behavior inspected.
- Tests independently executed or evidence independently examined.
- Findings classified as **Confirmed**, **Needs correction**, **Blocked**, or **Not tested**.
- Reproduction details or supporting evidence for each defect.
- Recheck status for previously reported findings.

### Smith's acceptance decision

Smith records the final disposition: **Accepted**, **Rejected**, or **Changes requested**. Acceptance is a project-management decision made after considering implementation and QA evidence.

## 6. Relationship to other project documents

- [MASTER_PLAN.md](MASTER_PLAN.md) defines product goals, technical baseline, project guardrails, and definition of done.
- [TASKS.md](TASKS.md) tracks actionable work and priorities.
- [PROGRESS.md](PROGRESS.md) records execution history, decisions, test evidence, and blockers.
- This document defines who is authorized and accountable for each part of the development and review process.

If a task document and this governance document appear to conflict on role authority or merge control, this document governs team responsibilities; Smith resolves project-level ambiguity.
