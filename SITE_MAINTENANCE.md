# Website Maintenance Guide

## Project overview
A static, bilingual personal website hosted with GitHub Pages from the `main` branch.

## Structure
- `index.html` — root redirect to the Persian homepage.
- `fa/index.html` — Persian homepage.
- `fa/about.html` — Persian About page.
- `fa/Resume.pdf` — Persian resume PDF.
- `en/index.html` — English homepage.
- `en/about.html` — English About page.
- `fa/projects.html` — Persian projects and practical experience.
- `en/projects.html` — English projects and practical experience.
- `en/Amir_Ahmad_Hashemi_CV.pdf` — English resume PDF.
- `css/style.css` — shared design system and responsive styles.
- `images/profile.jpg` — profile image.
- `images/favicon.svg` — site icon.
- `robots.txt` and `sitemap.xml` — search engine discovery.
- `404.html` — bilingual not-found page.
- `AUTONOMOUS_TASKS.md` — prioritized development queue.
- `WORK_LOG.md` — factual record of changes and checks.

## Editing content safely
1. Keep Persian pages in RTL and English pages in LTR; preserve the correct `lang` attribute.
2. Keep the Persian and English portfolio pages aligned, and link them from the homepage and About-page navigation.
2. Keep the two homepages aligned on education, training, practical experience, projects, and contact details.
3. Do not describe training packages as vendor-issued certifications unless the credential itself is verified. In particular, MCSA 2025 is a five-course training package, not an official Microsoft MCSA certification.
4. Do not invent dates, employment duration, job titles, language proficiency, credentials, clients, or project outcomes.
5. The Delta Engineering network project should remain described as a small office network for approximately 15 computers and 3 cameras.
6. K20 Tipax should remain identified as an internship.
7. Do not add certificate file downloads unless explicitly requested; the current downloadable files are the resumes.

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

## SEO
- Keep canonical URLs and reciprocal `hreflang` links accurate.
- Add every public indexable page to `sitemap.xml`; do not include the 404 page.
- Keep `robots.txt` sitemap reference synchronized with the deployed site URL.
- Structured data must only describe verifiable facts.

## Before publishing
- Check all local paths and fragment links.
- Check HTML nesting and unique IDs.
- Validate JSON-LD and sitemap XML.
- Verify that resume PDFs and profile assets exist.
- Review the diff before committing and check the Pages deployment result.
