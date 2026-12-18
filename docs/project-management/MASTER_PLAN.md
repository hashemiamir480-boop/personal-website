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


## Continuous execution protocol — bilingual destination rollout

The next implementation mission is a single, end-to-end delivery. The implementer should proceed through the phases below without pausing for routine approval after each small change. Pause only for a genuine blocker, a material scope conflict, missing owner-only information, or a potentially destructive action that cannot be safely resolved.

### Execution phases and dependencies
0. **Baseline and preservation audit (prerequisite):** inspect the live repository tree, all six current localized HTML pages, shared CSS, scripts, sitemap, robots, contact.vcf, and referenced assets. Record the base commit and baseline validator result. Capture homepage content/section structure so it can be regression-checked.
1. **Shared architecture and route map:** define a consistent navigation/page-shell pattern that fits the existing static-site architecture. Map every Persian destination to its English equivalent and vice versa. Avoid unnecessary frameworks or dependencies.
2. **Build the missing page pairs:** implement fa/en Skills, Courses, and Contact pages as six independent HTML documents. Preserve the existing About and Projects pages unless small compatibility edits are required. Keep language pairs aligned in factual scope and navigation.
3. **Integrate navigation:** update both homepages and all destination pages to expose the five standalone destinations. Keep existing homepage sections and their content intact; do not remove or convert them merely because standalone pages now exist.
4. **SEO and discovery:** update canonical URLs, reciprocal hreflang, Open Graph/Twitter metadata, and sitemap entries for all ten destination documents. Preserve robots.txt and any existing structured data where valid.
5. **Automated validation:** extend the existing dependency-free validator and CI checks to cover all ten pages, route reachability, language parity, metadata alternates, sitemap coverage, local assets, semantic structure, and homepage-content preservation where practicable.
6. **Quality and regression pass:** inspect RTL/LTR, mobile navigation, no-JavaScript fallback, keyboard focus, Escape behavior, visible focus, reduced motion, external-link safety, and responsive CSS. Use browser automation/screenshots and Lighthouse only if an actual browser/runtime is available; otherwise explicitly report these checks as not performed rather than implying success.
7. **Delivery:** run the validator, inspect the complete diff, fix discovered regressions, update TASKS and PROGRESS with evidence, push a dedicated implementation branch, open a new implementation PR, and report CI status. Do not merge. Do not claim production deployment until a post-merge Pages deployment is actually verified.

### Definition of Ready
- The implementer has read this plan, TASKS, PROGRESS, and SITE_MAINTENANCE.
- The current main branch and base SHA have been inspected.
- All existing homepage content, verified facts, contact details, and assets that must be preserved have been identified.
- Any unknown personal fact is treated as unknown, not guessed.

### Definition of Done
- All ten standalone destination files exist and are linked from both homepages.
- Existing homepage sections remain present and materially unchanged except for navigation links and explicitly necessary, documented compatibility edits.
- All ten pages have consistent localized navigation and reciprocal page-to-page language switching.
- All factual content is verified; no credentials, proficiency levels, dates, roles, or achievements are invented.
- Metadata, sitemap, accessibility, responsive behavior, and validator coverage meet the acceptance criteria.
- The validator and PR CI pass; the full diff is reviewed.
- Implementation PR is open and unmerged, with a precise report of any unavailable manual/browser tests.
- No deployment claim is made before a verified post-merge Pages run.

Time estimates are intentionally not committed: execution is acceptance-criteria-driven, and the repository baseline has to be inspected before effort can be estimated responsibly.
