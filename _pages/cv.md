---
title: CV
title_ko: 연구 이력 (CV)
layout: academic
permalink: /cv/
author_profile: false
use_math: false
classes: academic-cv
---

<header class="academic-page-heading">
  <p class="academic-eyebrow">Minsuk Sung · 성민석</p>
  <h1>{% include localized.html en="Curriculum Vitae" ko="연구 이력 (CV)" %}</h1>
  <p>{% include localized.html en=site.data.profile.position ko=site.data.profile.position_ko %} · {% include localized.html en=site.data.profile.institution ko=site.data.profile.institution_ko %}</p>
  {% include academic-links.html %}
  <p class="academic-cv__actions">
    <a class="academic-button" data-language="en" lang="en" href="{{ '/assets/cv/minsuk-sung-cv.pdf' | relative_url }}">Download PDF <span aria-hidden="true">↓</span></a>
    <a class="academic-button" data-language="ko" lang="ko" href="{{ '/assets/cv/minsuk-sung-cv-ko.pdf' | relative_url }}">PDF 다운로드 <span aria-hidden="true">↓</span></a>
  </p>
</header>

{% include cv-content.html %}
