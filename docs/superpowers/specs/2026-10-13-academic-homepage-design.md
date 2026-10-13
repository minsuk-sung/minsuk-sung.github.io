# Academic homepage and technical blog

## Intent

Use minsuksung.com as Minsuk Sung's academic homepage, CV, project portfolio, and technical blog. Home · Project · Blog · CV is the main navigation. LinkedIn remains the place for an industry-oriented career summary.

## Approved direction

The user approved a researcher homepage with a technical blog, chose Project instead of Research, provided ORCID/Scholar/ResearchGate profiles, and requested nextlevelbuilder/ui-ux-pro-max-skill. The reference is youhyun-sung.github.io: a substantial portrait and affiliation card, research interests, academic links, and dedicated content pages.

Preserve Jekyll and GitHub Pages. Use a shared navigation on all pages, a spacious academic layout for the homepage/project/CV/blog index, and the existing article layouts for posts. Keep all seven published article paths and assets. Preserve About, tags, categories, search, feed, and existing article mathematics.

## Visual direction

Use a white page with a restrained pastel hero band and a centered portrait/affiliation card. Use scholarly navy #1E3A5F, foreground #0F172A, muted text #475569, and a light #F8FAFC surface. Following the user's typography revision, use Pretendard Variable for both English and Korean headings and body text, while retaining monospace for article code. Keep visible focus, minimum 44px navigation targets, native links, responsive stacking, and reduced-motion support.

Provide an English/Korean header switch for the profile, project descriptions, CV, and site interface. Detect the browser's preferred language on first visit, retain an explicit choice between pages, and support shareable ?lang=en / ?lang=ko URLs. Existing blog articles keep their original language. The English academic content remains readable without JavaScript.

Source: ui-ux-pro-max .claude/skills/ui-ux-pro-max/SKILL.md, academic palette/typography and Swiss Modernism guidance. The generated newsletter and storytelling patterns did not fit this task and are intentionally not used.

## Content and routes

- /: profile, affiliation, research interests, links, project previews, selected existing posts.
- /project/: accurately labeled research interests and algorithmic trading work; no invented achievements, repository links, or publications.
- /blog/: all published posts plus tags, categories, search, and feed access.
- /cv/: existing verified education, research, publications, teaching, awards, and experience; PDF link only when a real file is configured.
- /about/: remains accessible with the existing biography.
- /page2/: directs previous pagination visitors to the complete blog index.

Profile data is editable in _data/profile.yml; project summaries in _data/projects.yml. Use the exact user-supplied academic URLs. ORCID has no public works; Scholar lists the 2019 FedCSIS publication. Existing biography supplies the remainder. Do not fabricate recent news or paper status.

## Domain

The user already changed GitHub Pages to minsuksung.com and the resulting CNAME commit is included. Set the site URL and generated canonical/feed/sitemap URLs to https://minsuksung.com. Cloudflare DNS currently lacks root A records; the user was given GitHub's four A-record addresses. Domain HTTPS issuance and the old blog subdomain redirect need external DNS/rule changes; do not claim these are configured without evidence.

## Validation

Validate a real Jekyll build with a Python integration check of routes, profile links, canonical URLs, old article paths, and internal navigation. Test against the current Pages artifact first to demonstrate missing new routes. Validate responsive layout and accessibility using the requested design skill's checks. Use a fresh reviewer before integrating the change.
