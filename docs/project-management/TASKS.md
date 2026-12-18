# Autonomous Website Development Tasks

Last reviewed: 2026-12-19
Branch: docs/plan-bilingual-navigation-pages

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
- [COMPLETED] Improve mobile navigation semantics, first-link focus on open, Escape-key closing with focus return, outside-click closing, and focus transfer to in-page targets.
- [COMPLETED] Add keyboard focus styling, skip navigation, and reduced-motion support.
- [COMPLETED] Add branded SVG favicon and apply it across all site pages.
- [COMPLETED] Add a bilingual custom 404 page.
- [COMPLETED] Add SITE_MAINTENANCE.md with content, deployment, SEO, and safety guidance.
- [COMPLETED] Add a dependency-free Python static validator and GitHub Actions workflow for future pushes and pull requests.
- [COMPLETED] Verify referenced resume PDFs and profile image exist through GitHub repository directory listings.
- [COMPLETED] Run static source QA: HTML tag nesting, unique IDs, in-page anchors, local file references, JSON-LD syntax, sitemap coverage, CSS brace balance, accessibility hooks, and factual-content assertions.

## In progress
- [COMPLETED] Verify expanded static validation workflow: GitHub Actions runs 19 and 20 passed on the current site changes.
- [COMPLETED] Verify GitHub Pages build and deploy jobs succeeded for commit 804b9328 (run 107).
- [BLOCKED] Perform actual browser rendering, responsive viewport screenshots, keyboard interaction tests, and Lighthouse audits; no browser automation or visual inspection runtime is available in this execution session.

## Next priorities
- [COMPLETED] Refine scripts/validate_site.py based on GitHub Actions feedback; the strengthened validator now passes.
- [PENDING] Inspect image dimensions and compression; preserve the original portrait unless a safe optimization is proven.
- [PENDING] Perform visual review at narrow mobile, tablet, laptop, and wide desktop breakpoints when a browser runtime is available.
- [PENDING] Evaluate additional performance improvements only after measuring the current site.
- [COMPLETED] Reassess reciprocal hreflang and sitemap coverage; all four public content pages are listed with language alternates.

## Guardrails
- Preserve the existing dark/gold visual identity.
- Do not invent dates, credentials, employment duration, job titles, language proficiency, or project outcomes.
- Preserve contact details and user-approved facts.
- Do not delete existing assets or rewrite unrelated content.
- Commit only inspected changes and record unavailable tests honestly.


## Newly completed expansion
- [COMPLETED] Add standalone Persian and English Projects & Practical Experience pages, using only the two verified experience entries.
- [COMPLETED] Link both portfolio pages from the homepages and About pages; add reciprocal language switching.
- [COMPLETED] Add both portfolio URLs to the sitemap with reciprocal fa/en hreflang.

## New priorities
- [SUPERSEDED] Earlier suggestion to avoid additional standalone pages is obsolete. The approved scope requires five standalone destination pages per language (ten total); follow the current objective and acceptance criteria below.
- [MEDIUM] Inspect image dimensions and compression to identify safe performance improvements.
- [MEDIUM] Extend automated checks for reciprocal language alternates and public-page navigation reachability.
- [BLOCKED] Browser screenshots, real-device responsive review, interactive keyboard testing, and Lighthouse audits remain unavailable in this execution environment.


## 2026-12-18 continuation
- [COMPLETED] Reconciled the live main branch and previous checkpoint; starting HEAD `a0da4ea23134e0afee64d0f87ce170cdb53a3353`.
- [COMPLETED] Strengthen static QA for reciprocal fa/en metadata, sitemap language alternates, and homepage navigation reachability.
- [COMPLETED] Remove unverified task-level details from the Delta project description; retain only the confirmed project scope and scale.
- [IN PROGRESS] Latest HEAD `0d6e29da0996d8de9989cea86c4fe2e124b574d1`; static checks run 50377015870 and Pages run 50377013650 are queued. Previous validator batch passed run 50376889042 on commit 1911f3a.
- [COMPLETED] Review navigation links and mobile menu hooks across all six localized pages; confirmed both language homepages reach About and Projects and each page includes Escape/outside-click menu handling.
- [COMPLETED] Extend HTML validation to enforce RTL/LTR direction and one primary H1 per localized page.
- [BLOCKED] Browser screenshots, real-device tests, and Lighthouse remain unavailable without a browser runtime.

- [COMPLETED] Add intrinsic 640×640 dimensions to the high-priority profile image to reserve its layout space and reduce image-related layout shift.

- [COMPLETED] Add a no-JavaScript navigation fallback across all six localized pages; JavaScript-enabled mobile navigation retains its interactive menu.
- [COMPLETED] Remove residual unverified home-lab wording and replace an overly broad internship description with the verified project/location.
- [COMPLETED] Add a downloadable vCard contact file and bilingual save-contact action using the contact details already published on the site.
- [COMPLETED] Extend static validation to guard the progressive-enhancement fallback and vCard integrity.
- [BLOCKED] Real browser/no-JavaScript rendering, screen-reader testing, responsive screenshots, and Lighthouse remain unavailable without a browser runtime.

- [COMPLETED] Add a single semantic main landmark to both homepages and make the skip-link target focusable.
- [COMPLETED] Mark contact glyph wrappers as decorative and provide an accessible name for the Persian network illustration.
- [COMPLETED] Extend the validator to require exactly one main landmark on every localized public page.

- [COMPLETED] Make the main landmark focusable on every localized page so skip navigation transfers keyboard focus consistently.
- [COMPLETED] Add a preconnect hint for the jsDelivr font stylesheet host used by the Persian typography.
- [COMPLETED] Extend static validation to require a focusable main landmark on each localized page.

- [COMPLETED] Add a static security regression check requiring noopener and noreferrer on all target=_blank links.

- [COMPLETED] Complete social-sharing metadata for both About pages and require Open Graph/Twitter metadata on all localized public pages.

- [COMPLETED] Keep the global copyright footer outside the main content landmark while preserving the focusable skip-navigation target.

- [COMPLETED] Prevent Escape from moving focus to a hidden mobile-menu button when the menu is already closed.

- [COMPLETED] Add CI coverage for Escape-key handling so focus is returned only when the navigation menu was open.


## Current objective — create five standalone bilingual destination pages
- [IN PROGRESS] Build five distinct standalone HTML pages in Persian and English: About, Skills, Courses/Training, Portfolio, and Contact.
- [PENDING] Preserve existing `fa/about.html`, `en/about.html`, `fa/projects.html`, and `en/projects.html`; create `skills.html`, `courses.html`, and `contact.html` in both language directories.
- [PENDING] Populate Skills and Courses pages using only verified information already present in the site/resume and approved project context. Do not invent skills, levels, certificates, course details, or dates.
- [PENDING] Create dedicated Contact pages with the existing approved contact methods and working Telegram, WhatsApp, LinkedIn, email, and vCard actions where those details are already available.
- [PENDING] Add consistent navigation and reciprocal language switching across all ten localized destination pages.
- [PENDING] Update homepage navigation to link to the new standalone pages, without replacing, deleting, or converting existing homepage sections. The homepage content must otherwise remain intact.
- [PENDING] Update sitemap.xml, canonical URLs, hreflang, Open Graph/Twitter metadata, and static validator coverage for all ten destination pages.
- [PENDING] Verify paths, internal links, responsive/mobile navigation, no-JavaScript fallback, keyboard accessibility, and RTL/LTR direction.
- [PENDING] Run `python scripts/validate_site.py`, review the complete diff, and confirm GitHub Actions validation passes.
- [PENDING] Verify GitHub Pages deployment after merge before declaring the rollout live.

### Scope decision
The product owner explicitly requires five separate HTML pages per language (ten localized destination documents total). Skills, Courses, and Contact must not remain homepage-section-only destinations. Existing homepage sections may remain as they are; do not remove or rewrite them as part of this mission.

### Acceptance criteria
1. Persian and English each have five distinct destination HTML files: About, Skills, Courses, Portfolio, and Contact.
2. All ten pages contain consistent localized primary navigation and working reciprocal language switching.
3. Both homepages link to the five standalone pages; existing homepage content and sections remain intact.
4. Skills, Courses, and Contact pages contain accurate, verified, useful content with no invented claims.
5. All pages have correct RTL/LTR, metadata, canonical/hreflang, social previews, sitemap entries, accessibility, and responsive behavior.
6. Static validator and CI pass; deployment is checked after merge.

- [IN PROGRESS] Build the approved ten standalone bilingual destination pages and shared five-destination navigation.
- [COMPLETED] Created Persian and English Skills, Courses, and Contact standalone pages; updated existing About and Projects navigation and both homepage navigation bars.
- [COMPLETED] Added equivalent-page language switching, per-page canonical/hreflang/social metadata, and sitemap entries for all twelve localized URLs (homepages plus ten destinations).
- [IN PROGRESS] Extend and run static validation; verify CI and review the complete pull-request diff.

## Ten-page rollout — final status
- [COMPLETED] All five standalone destinations exist in both languages: About, Skills, Courses, Projects, and Contact.
- [COMPLETED] All ten destination pages and both homepages expose the five destination links and equivalent-page language switching.
- [COMPLETED] Canonical URLs, reciprocal hreflang, Open Graph/Twitter metadata, and sitemap coverage are validated.
- [COMPLETED] Static validator passed in GitHub Actions run 50392926525 for PR #3 (commit 0d1e13978b96b31d187a723c8405fed10aeffdd5).
- [BLOCKED] Browser screenshots, real-device keyboard/screen-reader testing, and Lighthouse require a browser runtime; none is claimed.
- [PENDING REVIEW] PR #3 remains open and unmerged by design.
