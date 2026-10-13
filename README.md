# Minsuk Sung · 성민석

Academic homepage, project portfolio, CV, and technical blog at https://minsuksung.com.
Built with Jekyll and the Minimal Mistakes theme; hosted on GitHub Pages.

## Content

- Home: index.html
- Academic profile and links: _data/profile.yml
- Project summaries: _data/projects.yml
- CV: _pages/cv.md and _includes/cv/en.md / _includes/cv/ko.md
- Blog posts: _posts/
- Navigation: _data/navigation.yml
- Academic styles: assets/css/academic.css

Keep existing post filenames and categories when updating articles so their public URLs remain stable.
The older About, tags, categories, search, and feed routes remain available.

## Language and fonts

The header switches between English and Korean. The initial language follows the
browser preference; explicit ?lang=en or ?lang=ko links take priority. The selected
language is retained between pages and reloads. Without JavaScript, the English
profile and CV remain readable. Blog articles retain their original language.

Edit both language variants when changing profile/project data, localized template
labels, or CV Markdown. About reuses the CV content so both pages stay consistent.
Typography uses Pretendard Variable v1.3.9 through its dynamic subset stylesheet;
article code blocks keep the theme's monospace font.

## Local preview

Use Ruby 3.3 and Bundler:

    bundle install
    bundle exec jekyll serve

Open http://localhost:4000. To validate a production build:

    bundle exec jekyll build
    python3 scripts/check_site.py _site

The Site validation GitHub Actions workflow performs the same build and link checks and uploads a site-preview artifact.

## Domain

GitHub Pages publishes the main branch. CNAME and _config.yml use minsuksung.com.
Cloudflare DNS records can use DNS-only CNAME flattening:

| Name | Type | Target | Proxy |
| --- | --- | --- | --- |
| @ | CNAME | minsuk-sung.github.io | DNS only |
| www | CNAME | minsuk-sung.github.io | DNS only |

To preserve old blog.minsuksung.com links, create a proxied blog CNAME and a Cloudflare Single Redirect rule:

- Match: http.host eq "blog.minsuksung.com"
- Dynamic target: concat("https://minsuksung.com", http.request.uri.path)
- Status: 301
- Preserve query string: enabled

The blog hostname must be proxied for Cloudflare redirect rules to execute. This redirect is a DNS/account setting, not something the site's CNAME file configures.

## Design

Academic palette, typography, keyboard focus, and responsive-layout guidance were drawn from
[UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill).
The design and implementation notes are in docs/superpowers/.

Theme attribution: [Minimal Mistakes](https://github.com/mmistakes/minimal-mistakes), MIT license. See LICENSE.
