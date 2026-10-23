---
title: About
title_ko: 소개
permalink: /about/
layout: academic
author_profile: false
use_math: false
classes: academic-cv
---

<header class="academic-page-heading">
  <p class="academic-eyebrow">Minsuk Sung · 성민석</p>
  <h1>{% include localized.html en="About me" ko="소개" %}</h1>
  <p>{% include localized.html en="I am a Ph.D. student in Artificial Intelligence at Korea University, working in the Cognitive Systems Lab under the supervision of Christian Wallraven." ko="고려대학교 인공지능학과 박사과정에서 Christian Wallraven 교수님의 지도를 받으며 Cognitive Systems Lab에서 연구하고 있습니다." %}</p>
  <p>{% include localized.html en=site.data.profile.introduction ko=site.data.profile.introduction_ko %}</p>
  <p><a href="{{ '/cv/' | relative_url }}">{% include localized.html en="View CV" ko="CV 보기" %} <span aria-hidden="true">↗</span></a> · <a href="{{ site.data.profile.lab_url }}">Cognitive Systems Lab</a> · <a href="{{ site.data.profile.lab2_url }}">{{ site.data.profile.lab2 }}</a></p>
  {% include academic-links.html %}
</header>

{% include cv-content.html %}
