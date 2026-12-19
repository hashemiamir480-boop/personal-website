# Project Master Plan

## Purpose
Maintain and steadily improve a bilingual Persian/English personal portfolio website, while keeping the repository easy to understand and safe to maintain.

## Product goals
- Present an accurate, professional profile in Persian and English.
- Keep RTL Persian and LTR English experiences consistent.
- Showcase verified skills, training, projects, and practical experience.
- Make contact and resume access straightforward.
- Preserve the established dark-and-gold visual identity.
- Keep the site fast, accessible, responsive, and discoverable by search engines.

## Technical baseline
- Static HTML and shared CSS; no backend is required.
- GitHub Pages publishes the repository root from `main`.
- Local validation: `python scripts/validate_site.py`.
- CI: `.github/workflows/validate-site.yml`.
- Public language pages live under `fa/` and `en/`.

## Team governance

The official team roles, authority boundaries, independent QA process, and Pull Request merge controls are defined in [TEAM_ROLES.md](TEAM_ROLES.md). Follow that document for responsibility assignments and review workflow.

## Working protocol
1. Read this plan, `docs/project-management/TASKS.md`, and `docs/project-management/PROGRESS.md` before making changes.
2. Inspect the current repository state; never assume a previous checkpoint is still current.
3. Select the highest-priority actionable task and keep the change narrowly scoped.
4. Preserve verified facts and existing functionality. Do not invent credentials, dates, employment duration, proficiency, clients, or outcomes.
5. Run the static validator and any relevant additional checks.
6. Review the diff for regressions and unrelated edits.
7. Update TASKS and PROGRESS with evidence; mark a task complete only after validation.
8. Prefer a focused branch and pull request. Do not force-push or rewrite history.
9. If a task cannot be completed, record the blocker and exact next step rather than claiming success.

## Content guardrails
- K20 is an internship, not employment.
- Delta Engineering was a small office network project of approximately 15 computers and 3 cameras.
- MCSA 2025 refers to a five-course training package, not an official Microsoft certification.
- Do not publish certificate downloads unless explicitly requested.
- Keep Persian and English facts aligned.

## Quality requirements
- Maintain semantic HTML, keyboard accessibility, visible focus, skip navigation, and reduced-motion support.
- Preserve valid local links, unique IDs, metadata, reciprocal language alternates, and sitemap coverage.
- Test mobile and desktop layouts when a real browser is available. Clearly label unavailable tests.
- Do not optimize assets or alter visual design without checking the actual impact.

## Definition of done
A task is done only when the intended change exists, relevant automated checks pass, the diff has been reviewed, and the task tracker and progress log accurately describe the result.


## Current navigation and page rollout
- The five primary destinations in both Persian and English are About, Skills, Courses/Training, Portfolio, and Contact.
- Each destination MUST be a separate standalone HTML document in each language: ten localized destination pages in total.
- Required paths in both `fa/` and `en/`: `about.html`, `skills.html`, `courses.html`, `projects.html`, and `contact.html`.
- Preserve the existing `about.html` and `projects.html` pages; create the missing Skills, Courses, and Contact pages in both languages.
- Existing homepage sections must remain intact. Adding standalone pages does not authorize deleting, replacing, or converting homepage content.
- Both homepages and all ten destination pages must expose consistent localized navigation to the five standalone destinations.
- Each language switch must open the equivalent destination in the other language (for example, `fa/skills.html` ↔ `en/skills.html`).
- The rollout is complete only after all ten pages, navigation, reciprocal language switching, SEO metadata, sitemap coverage, static validation, and CI have been verified.
