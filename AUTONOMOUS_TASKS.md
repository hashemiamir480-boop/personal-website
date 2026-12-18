# Autonomous Website Development Tasks

Last reviewed: 2026-12-18
Branch: main

## Completed
- [COMPLETED] Inspect repository metadata and confirm public GitHub Pages repository.
- [COMPLETED] Inspect root redirect, Persian homepage, English homepage, shared stylesheet, and Persian About page.
- [COMPLETED] Identify high-impact content accuracy issue: Persian homepage displayed an unsupported "2 years/work experience" statistic.
- [COMPLETED] Identify SEO gap: no robots.txt or sitemap.xml currently exists.
- [COMPLETED] Identify accessibility improvements: mobile menu lacks expanded-state semantics and shared stylesheet lacks explicit focus-visible and reduced-motion safeguards.

## In progress
- [IN PROGRESS] Perform deeper browser-level responsive and visual QA; browser automation is not available in the current connector session.
- [PENDING] Review structured data opportunities without inventing credentials or employment history.
- [COMPLETED] Add skip-to-main-content links to all three primary content pages.

## Completed
- [COMPLETED] Replace unsupported Persian "work experience" duration-style statistic with a factual "practical experience and internship" label.
- [COMPLETED] Add Persian page description, author, canonical URL, and bilingual hreflang metadata.
- [COMPLETED] Correct English-to-Persian language switch and hreflang target to the actual /fa/ page.
- [COMPLETED] Add accessible mobile menu labels, controls, expanded state, and automatic close-on-navigation across the Persian homepage, English homepage, and About page.
- [COMPLETED] Add visible keyboard focus styling and reduced-motion safeguards to shared CSS.
- [COMPLETED] Add robots.txt and bilingual sitemap.xml.
- [COMPLETED] Run static assertions for metadata, navigation state, reduced motion, sitemap, and factual claim removal.

## Backlog
- [PENDING] Review image dimensions, formats, and compression; do not replace the owner's portrait without a verified source.
- [PENDING] Audit resume download targets and ensure labels match the actual repository assets.
- [PENDING] Review structured data opportunities without inventing credentials or employment history.
- [PENDING] Review cross-language content parity and responsive layout edge cases.
- [PENDING] Add a concise project maintenance guide if it improves future maintainability.

## Guardrails
- Preserve the existing dark/gold visual identity.
- Do not invent dates, credentials, employment duration, proficiency levels, or project outcomes.
- Preserve contact details and existing user-approved facts.
- Do not delete existing assets or rewrite unrelated content.
- Commit only changes that have been inspected and validated as far as the available tools permit.
