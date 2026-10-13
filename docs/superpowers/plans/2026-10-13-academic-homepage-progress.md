# Execution ledger — plan: docs/superpowers/plans/2026-10-13-academic-homepage.md

- Spec: docs/superpowers/specs/2026-10-13-academic-homepage-design.md
- Base: cd86e87 (user's CNAME update)
- Workspace: existing checkout, feature branch feat/academic-homepage
- Authorization: user approved homepage/blog direction and requested implementation, Project route, academic profiles, and external design skill.
- Pre-flight: profile/project data feed academic templates; shared navigation must also preserve post navigation/search.
- Task 1: baseline generated-site check failed as expected on missing Project/CV/blog routes and absent academic links; also detected old broken article links, now corrected.
- Task 2: templates, structured data, CV, blog index, shared navigation, metadata implemented. Design subagent owns only assets/css/academic.css.
- CI 38365248872: expected Jekyll build failed on missing kramdown-parser-gfm; explicit dependency added to match configured GFM Markdown.
- Review: restored a secondary About link in the homepage introduction while keeping four main navigation entries.
- Task 2: complete. CI 38365596512 passed the real Jekyll build and generated-site validator; downloaded artifact passed the same checks.
- Rendered review: navigation, images, overflow, 44px targets, desktop/mobile search passed. The visit-CV/return-Home check exposed a visited-link specificity bug hiding the CV button label; scoped CSS fix verified after actual CV navigation on desktop and mobile.
- Independent code review: no remaining structural blockers; missing Markdown parser and About discovery findings addressed.
- External state: user configured Cloudflare root and www CNAME records. All three queried resolvers return correct targets. GitHub approved the minsuksung.com certificate; verified HTTPS 200 and HTTPS enforcement. www certificate remains pending.

- Task 3: complete. PR #1 merged; main commit fb393ab passed Site validation 38366800860 and Pages deployment 38366801168. Live Home, Project, and CV verified HTTPS 200 with new navigation and academic links.
- Remaining account/service state: root HTTPS is valid/enforced; www HTTPS certificate is not yet valid. Legacy blog hostname forwarding is documented for Cloudflare and has not been configured through this environment.
