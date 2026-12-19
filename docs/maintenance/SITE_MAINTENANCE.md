# Website Maintenance Guide

## Project overview
A static, bilingual personal website hosted with GitHub Pages from the `main` branch.

## Website structure
- `index.html` — root redirect to the Persian homepage.
- `fa/` — Persian homepage (`index.html`) and five standalone destination pages: `about.html`, `skills.html`, `courses.html`, `projects.html`, and `contact.html`; the Persian resume PDF is also stored here.
- `en/` — English homepage (`index.html`) and five standalone destination pages: `about.html`, `skills.html`, `courses.html`, `projects.html`, and `contact.html`; the English resume PDF is also stored here.
- `css/style.css` — shared design system, homepage styles, and responsive styles reused by both language versions and all standalone destination pages.
- `images/` — profile image and site icons.
- `contact.vcf` — downloadable contact card.
- `robots.txt` and `sitemap.xml` — search engine discovery.
- `404.html` — bilingual not-found page.
- `scripts/` — dependency-free static validation and supporting project scripts; `scripts/validate_site.py` validates page structure, local references, metadata, sitemap coverage, and related static invariants.
- `.github/workflows/validate-site.yml` — GitHub Actions workflow that runs the static validator for pushes to `main` and pull requests targeting `main`.

## Project documentation
- `docs/project-management/MASTER_PLAN.md` — goals, architecture, guardrails, and development protocol.
- `docs/project-management/TASKS.md` — prioritized development queue and task status.
- `docs/project-management/PROGRESS.md` — factual record of changes and checks.
- `docs/maintenance/SITE_MAINTENANCE.md` — this guide.

## Homepage and destination-page architecture
- `fa/index.html` and `en/index.html` are the language-specific homepages. Preserve their existing homepage sections; the five primary destinations are separate pages rather than replacements for those sections.
- Each language directory contains five standalone destinations: About, Skills, Courses, Projects/Portfolio, and Contact.
- Both language versions load the same `../css/style.css`; keep shared layout and responsive changes centralized unless a language-specific exception is necessary.
- Keep primary navigation and equivalent-page language switching consistent across both homepages and all ten destination pages.

## Editing content safely
1. Keep Persian pages in RTL and English pages in LTR; preserve the correct `lang` attribute.
2. Keep the Persian and English portfolio pages aligned, and link them from the homepage and About-page navigation.
3. Keep the two homepages aligned on education, training, practical experience, projects, and contact details.
4. Do not describe training packages as vendor-issued certifications unless the credential itself is verified. In particular, MCSA 2025 is a five-course training package, not an official Microsoft MCSA certification.
5. Do not invent dates, employment duration, job titles, language proficiency, credentials, clients, or project outcomes.
6. The Delta Engineering network project should remain described as a small office network for approximately 15 computers and 3 cameras.
7. K20 Tipax should remain identified as an internship.
8. Do not add certificate file downloads unless explicitly requested; the current downloadable files are the resumes.

## Design and accessibility
- Preserve the dark palette, gold accent, shared typography, and existing visual language.
- Test both directions (RTL/LTR), mobile navigation, visible keyboard focus, skip links, and reduced-motion behavior after layout changes.
- Keep meaningful image alternative text and unique HTML IDs.
- Keep the above-the-fold profile image prioritized; only add explicit image dimensions after measuring the real source image.
- Keep internal links relative so the site continues working under the GitHub Pages project path.

## Deployment
- GitHub Pages is configured to publish from `main` at the repository root.
- A push to `main` triggers the Pages build and deployment workflow.
- Check the repository Actions tab after substantial changes. Do not assume a commit is live until the Pages workflow succeeds.
- The `.github/workflows/validate-site.yml` workflow runs `scripts/validate_site.py` on pushes to `main` and pull requests targeting `main`.
- GitHub Pages is static hosting; it does not provide a private backend, server-side secrets, or custom response headers through ordinary static files.

## Scripts, validation, and SEO
- Keep `scripts/validate_site.py` dependency-free unless an approved change requires otherwise; update its assertions when page architecture or required metadata changes.
- Keep `.github/workflows/validate-site.yml` aligned with the validator and verify the pull-request check after documentation or site changes.
- Keep canonical URLs, reciprocal `hreflang`, Open Graph, and Twitter card metadata accurate and language-appropriate.
- Add every public indexable page to `sitemap.xml`; the sitemap should cover both homepages and all ten standalone destination pages. Do not include the 404 page.
- Keep the `robots.txt` sitemap reference synchronized with the canonical deployed site URL.
- Structured data must only describe verifiable facts.

## Before publishing
- Check all local paths and fragment links.
- Check HTML nesting and unique IDs.
- Validate JSON-LD and sitemap XML.
- Verify that resume PDFs and profile assets exist.
- Review the diff before committing and check the Pages deployment result.
