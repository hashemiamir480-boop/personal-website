# Autonomous Website Development Tasks

Last reviewed: 2026-12-19

## Current repository and implementation status — reconciled 2026-12-19

- **Current main checkpoint:** `3896f4101274358a2bb4268b78c1a8b08cc1d150` (verified as the merge commit for PR #5 and the checked-out `main` HEAD in post-merge CI run #80).
- **PR #3 — Ten standalone bilingual destination pages:** [merged](https://github.com/hashemiamir480-boop/personal-website/pull/3); merge commit `c82b4f7449013348e23e2551476fcf4ec7e6ea7d`.
- **PR #4 — Formal team roles and QA workflow:** [merged](https://github.com/hashemiamir480-boop/personal-website/pull/4); merge commit `24d950d36e1f47297089011e70e733d8994a3697`.
- **PR #5 — Bilingual Skills, Courses and Contact redesign:** [merged](https://github.com/hashemiamir480-boop/personal-website/pull/5); merge commit `3896f4101274358a2bb4268b78c1a8b08cc1d150`.
- All three PRs are **CLOSED / MERGED**. No implementation PR among #3–#5 is currently awaiting merge.
- **Post-merge CI:** [run #80](https://github.com/hashemiamir480-boop/personal-website/actions/runs/50486655866) (`Static site checks`, event `push`, run ID `50486655866`) — **SUCCESS** on the current main checkpoint above. The job executed `python scripts/validate_site.py` and reported: `Static site validation passed: 14 HTML pages checked.`
- **Owner visual confirmation:** the owner confirmed that both live homepage URLs opened and that their visual output was satisfactory. This is owner-observed homepage confirmation, not a complete independent browser, responsive, accessibility, or Lighthouse audit.
- **Independent browser verification — Jonas Mission #006:** **BLOCKED / INCONCLUSIVE**. The test environment could not resolve or access the production domain; therefore the live browser result was not established.
- The ten standalone localized destination pages (About, Skills, Courses, Projects, Contact in Persian and English), bilingual navigation, and the Skills/Courses/Contact redesign are implemented and merged. The approved visual design and homepage content remain in place.
- Historical implementation and documentation checkpoints below are retained as records of what was known at the time. Any old OPEN / UNMERGED or pending-merge statement is historical and is superseded by this reconciliation; it is not the current repository state.

## Current outstanding work — evidence gaps and owner decisions

- [PENDING — QA] Complete live browser verification when a test environment can resolve and access the production domain.
- [PENDING — QA] Capture and review responsive layouts at mobile, tablet, and desktop breakpoints.
- [PENDING — QA] Complete keyboard and accessibility review, including assistive-technology/screen-reader checks.
- [PENDING — QA] Run Lighthouse and record measured performance, accessibility, best-practices, and SEO results. Do not infer scores before a real run.
- [BLOCKED — CONTENT-001] Resolve the education wording discrepancy only after the owner confirms the correct wording. Do not guess or edit personal education details before confirmation.
- [INFORMATIONAL / LOW PRIORITY — SEO-001] Metadata observation only; no urgent implementation action is authorized by this finding. Reassess during the next SEO review.
- Preserve all approved factual guardrails and existing course counts/statuses while carrying out QA or future content work.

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

## Completed historical validation checkpoints
- [COMPLETED] Expanded static validation workflow: GitHub Actions runs 19 and 20 passed on the then-current site changes.
- [HISTORICAL] GitHub Pages build and deploy jobs succeeded for main-branch commit 804b9328 (run 107); this earlier deployment record predates PR #3's later merge.
- [NOT TESTED] Browser rendering, responsive viewport screenshots, keyboard interaction tests, screen-reader testing, and Lighthouse audits have not been performed for the current PR branch.

## Historical priorities and current follow-up
- [COMPLETED] Refine scripts/validate_site.py based on GitHub Actions feedback; the strengthened validator passes.
- [COMPLETED] Inspect the profile image dimensions; the source image is 640×640 and retained without unmeasured compression changes.
- [NOT TESTED] Visual review at narrow mobile, tablet, laptop, and wide desktop breakpoints remains outstanding until a browser runtime is available.
- [COMPLETED] Reassess reciprocal hreflang and sitemap coverage; the current rollout covers both homepages and all ten standalone destination pages.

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


## Archived planning decision — 2026-12-19
The original planning checklist below was superseded by implementation. Its former pending items are intentionally not presented as current task statuses: the ten standalone pages, navigation, language switching, SEO metadata, sitemap coverage, and static validation were completed and are recorded in the current status above and the rollout checkpoint below. The acceptance criteria remain as historical scope documentation.

### Scope decision
The product owner explicitly requires five separate HTML pages per language (ten localized destination documents total). Skills, Courses, and Contact must not remain homepage-section-only destinations. Existing homepage sections remain intact.

### Acceptance criteria
1. Persian and English each have five distinct destination HTML files: About, Skills, Courses, Portfolio, and Contact.
2. All ten pages contain consistent localized primary navigation and working reciprocal language switching.
3. Both homepages link to the five standalone pages; existing homepage content and sections remain intact.
4. Skills, Courses, and Contact pages contain accurate, verified, useful content with no invented claims.
5. All pages have correct RTL/LTR, metadata, canonical/hreflang, social previews, sitemap entries, accessibility, and responsive behavior.
6. Static validator and CI pass; deployment is checked after merge.

## Ten-page rollout — implementation status at the previous checkpoint
- [COMPLETED] All five standalone destinations exist in both languages: About, Skills, Courses, Projects, and Contact.
- [COMPLETED] All ten destination pages and both homepages expose the five destination links and equivalent-page language switching.
- [COMPLETED] Canonical URLs, reciprocal hreflang, Open Graph/Twitter metadata, and sitemap coverage are validated.
- [COMPLETED] Static validator passed in GitHub Actions run 50392926525 for PR #3 (commit 0d1e13978b96b31d187a723c8405fed10aeffdd5).
- [BLOCKED] Browser screenshots, real-device keyboard/screen-reader testing, and Lighthouse require a browser runtime; none is claimed.
- [HISTORICAL — superseded by the 2026-12-19 merge reconciliation] At the time of this earlier checkpoint, PR #3 was open and unmerged.


## Latest documentation reconciliation checkpoint — 2026-12-19
- [COMPLETED] Reconciled the current branch and latest implementation SHA with PR #3.
- [COMPLETED] Recorded the successful static CI run 50393081552 against commit 24cfdee3301f16e52a6fcf2400ddf022c0b99039.
- [NOT TESTED] Browser, real-device, screen-reader, and Lighthouse validation remain unperformed.
- [HISTORICAL — superseded by the 2026-12-19 merge reconciliation] PR #3 was open and unmerged at this earlier checkpoint; it was subsequently merged with commit `c82b4f7449013348e23e2551476fcf4ec7e6ea7d`.
