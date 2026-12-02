# T7 agentic review (2 December 2026)
Reviewer: ChatGPT (GPT-6.2). Reviewed baseline: v0.4, dc331c2. Context: T1–T6 report, FR-01–10, NFR-01–07, AGENTS.md, index.html, styles.css, translations.js, app.js and quality-check.py. Scope: requirements, security, accessibility and maintainability.

## Student-reported local evidence
Student reported passing keyboard navigation (Tab/Enter), language switching and refresh persistence, another browser, university email recipient and proofreading EN/KK/RU. Independent tester: sister; laptop, Google Chrome (reported as Google); feedback: "Did not really had complains". Exact independent tasks and permission to identify tester not separately stated; no defect was reported. No Lighthouse or hosted evidence yet. v0.3 approval was indicated by proceeding to the quality stage; individual regression check outcomes were not explicitly restated.

## Findings and verification
- Requirements: 7 sections, 6 subjects, 4 coursework projects plus TSIS, 69 keys per language. The 25-check suite (13 static, 12 isolated Chromium) passed after the review correction. Normal URL delivery, HTTPS and Lighthouse remain untested.
- Security: local scripts, textContent for translations, best-effort storage, no contact-data submission; limited secret scan passes. Public academic email remains a spam risk. No claim of exhaustive security audit.
- Accessibility: focusable skip link, named native dialog, finite cursor and reduced-motion rules exist. Core contrast passes. Student keyboard test passed. Screen-reader testing is not established.
- Maintainability: separate files and test harness, no runtime packages. CSS contains layered version overrides; consolidate only after visual regression checks. No framework migration required.
- Defect R01: on v0.4 at 1280x800, clicking Contact resulted in hash #contact, active #projects, scrollY=max=2691. Cause: final section cannot reach header threshold. Corrected app.js to select Contact at page bottom (within 2px, when scrolling is possible). Added BR-contact-active; pass. Added three 320px width checks, all pass. Student retest pending.

## Decision log (student confirmation where needed)
A01 Accepted: AI proposed developer terminal and four statistics; student selected combined improvements; v0.2 and 11 student-reported checks.
A02 Accepted: AI proposed educational timeline and subject icons; student selected combined improvements; v0.2 and student-reported checks.
A03 Accepted: AI proposed visual hobbies and gaming-inspired achievement; student selected combined improvements; v0.2 and student-reported checks.
C01 Corrected: original AI selector used КАЗ/РУС; student requested KZ/RU. The implemented visible KZ/RU labels retain kk and ru internally. Reason: student preferred the cleaner appearance; technical language code remains correct.
R02 Rejected original proposal: AI offered stylized initials as the default profile image; student selected no profile image. The implemented hero contains no portrait or avatar. Student confirmed both privacy and a cleaner design as the reasons.

Student must verify important findings; rejection rationale is confirmed. Preserve complete actual prompts and responses from chat; the evidence index is not a substitute. Teacher approval pending.
