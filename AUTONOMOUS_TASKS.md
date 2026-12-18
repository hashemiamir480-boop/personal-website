# Autonomous Website Development Tasks

Last reviewed: 2026-12-18
Branch: main

## Completed
- [COMPLETED] Audit repository structure, root redirect, Persian and English homepages, both About pages, shared CSS, SEO files, and key assets.
- [COMPLETED] Add and maintain reciprocal Persian/English About pages with correct RTL/LTR direction and language switching.
- [COMPLETED] Align English and Persian profile claims with verified information; remove the unverified personal home-lab entry and unverified English proficiency level.
- [COMPLETED] Clarify that MCSA 2025 is a five-course training package, not an official Microsoft MCSA certification.
- [COMPLETED] Replace misleading Persian certificate wording with training/course terminology.
- [COMPLETED] Clarify the Delta Engineering project as a small office network for approximately 15 computers and 3 cameras.
- [COMPLETED] Preserve K20 as internship experience and avoid implying an employment duration.
- [COMPLETED] Add canonical URLs, reciprocal hreflang, Open Graph, Twitter card metadata, and Person JSON-LD to the appropriate pages.
- [COMPLETED] Add robots.txt and a sitemap covering all four public content pages.
- [COMPLETED] Improve mobile navigation semantics, close-on-navigation behavior, Escape-key closing with focus return, and outside-click closing.
- [COMPLETED] Add keyboard focus styling, skip navigation, and reduced-motion support.
- [COMPLETED] Add branded SVG favicon and apply it across all site pages.
- [COMPLETED] Add a bilingual custom 404 page.
- [COMPLETED] Add SITE_MAINTENANCE.md with content, deployment, SEO, and safety guidance.
- [COMPLETED] Add a dependency-free Python static validator and GitHub Actions workflow for future pushes and pull requests.
- [COMPLETED] Verify referenced resume PDFs and profile image exist through GitHub repository directory listings.
- [COMPLETED] Run static source QA: HTML tag nesting, unique IDs, in-page anchors, local file references, JSON-LD syntax, sitemap coverage, CSS brace balance, accessibility hooks, and factual-content assertions.

## In progress
- [COMPLETED] Verify static validation workflow: GitHub Actions run 8 passed after expanding checks for language attributes, titles, meta descriptions, image alt text, local paths, JSON-LD, sitemap targets, robots, and CSS.
- [IN PROGRESS] Verify GitHub Pages deployment after the latest navigation and homepage performance updates.
- [BLOCKED] Perform actual browser rendering, responsive viewport screenshots, keyboard interaction tests, and Lighthouse audits; no browser automation or visual inspection runtime is available in this execution session.

## Next priorities
- [PENDING] Run and refine scripts/validate_site.py based on the first GitHub Actions result.
- [PENDING] Inspect image dimensions and compression; preserve the original portrait unless a safe optimization is proven.
- [PENDING] Perform visual review at narrow mobile, tablet, laptop, and wide desktop breakpoints when a browser runtime is available.
- [PENDING] Evaluate additional performance improvements only after measuring the current site.
- [PENDING] Reassess SEO metadata and sitemap after deployment is confirmed.

## Guardrails
- Preserve the existing dark/gold visual identity.
- Do not invent dates, credentials, employment duration, job titles, language proficiency, or project outcomes.
- Preserve contact details and user-approved facts.
- Do not delete existing assets or rewrite unrelated content.
- Commit only inspected changes and record unavailable tests honestly.
