# Academic Homepage Implementation Plan

> **For agentic workers:** Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Deliver an academic homepage with Project, Blog, and CV pages while keeping published articles accessible.

**Architecture:** Keep the existing Jekyll theme and add an academic layout, shared navigation, structured profile/project data, and a scoped stylesheet. Validate generated HTML against the published site's route contracts.

**Tech Stack:** Jekyll, Liquid, Markdown, CSS, Python 3, GitHub Pages.

**Spec:** docs/superpowers/specs/2026-10-13-academic-homepage-design.md

## Global Constraints

- Preserve Jekyll and GitHub Pages.
- Preserve all seven published article paths and assets.
- Use Home · Project · Blog · CV main navigation.
- Use user-supplied ORCID, Google Scholar, and ResearchGate URLs.
- Do not fabricate papers, project results, news, or PDF CV downloads.
- CNAME and generated public metadata use minsuksung.com.

## Review Focus

- Article deep links survive the homepage and blog-index changes.
- Mobile navigation wraps without clipping and supports keyboard focus.
- Academic links are real links, not decorative inactive controls.
- Root canonical, sitemap, and feed URLs agree with the new domain.
- Existing navigation into About, search, tags, and categories still works.

### Task 1: Validate route contracts

**Files:** Create scripts/check_site.py, .github/workflows/site-validation.yml.

**Interfaces:** Consumes generated site directory; produces a nonzero exit on missing public routes, invalid metadata, or broken internal navigation.

- [ ] Obtain the current GitHub Pages artifact.
- [ ] Write generated-site integration checks and run against the baseline; expect failure on the missing Project/CV routes.
- [ ] Add a build/validation workflow preserving the current Jekyll dependencies.

### Task 2: Academic homepage and content

**Files:** Create _data/profile.yml, _data/projects.yml, _includes/academic-navigation.html, _includes/academic-links.html, _layouts/academic.html, assets/css/academic.css, _pages/project.html, _pages/cv.md, _pages/legacy-page2.html; modify index.html, _data/navigation.yml, _includes/head/custom.html, _layouts/default.html, _pages/category-blog.md, _config.yml.

**Interfaces:** Profile and project YAML drive Liquid templates; navigation uses the existing navigation data. Posts keep their existing layouts and URLs.

- [ ] Implement shared navigation, academic layout, and profile links.
- [ ] Build homepage, Project, CV, and complete blog index from established content.
- [ ] Preserve old pagination entry through a link/redirect to the blog index.
- [ ] Update domain metadata and remove home pagination.
- [ ] Run the Jekyll build and integration validation; expect success.

### Task 3: Review and publish

- [ ] Review rendered pages and the requested skill's accessibility/responsive checks.
- [ ] Request an independent code review and resolve material findings.
- [ ] Push the validated change to GitHub and verify the Pages build.
- [ ] Report live-domain DNS/HTTPS status accurately and supply the Cloudflare redirect rule when needed.
