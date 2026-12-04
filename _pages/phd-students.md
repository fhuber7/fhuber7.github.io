---
layout: page
title: phd students
permalink: /phd-students/
description: Current doctoral students with their research interests, and former PhD students I supervised with their dissertations, current positions and selected publications.
nav: true
nav_order: 5
---

{% comment %} Content lives in _data/phd_students.yml; styles in assets/css/main.scss ("PhD students page"). {% endcomment %}
{% assign current = site.data.phd_students | where: "status", "current" %}
{% assign former = site.data.phd_students | where: "status", "former" %}

## Current PhD students

<div class="student-grid student-grid-current">
{%- for s in current %}
<div class="student-card">
<div class="student-name">{% if s.website %}<a href="{{ s.website }}">{{ s.name }}</a>{% else %}{{ s.name }}{% endif %}</div>
<div class="student-meta">PhD student{% if s.since %} since {{ s.since }}{% endif %}</div>
{% if s.position %}<div class="student-position"><i class="fa-solid fa-briefcase"></i> {{ s.position }}</div>{% endif %}
{% if s.interests %}<div class="student-interests" aria-label="Research interests">{% for i in s.interests %}<span class="interest-tag">{{ i }}</span>{% endfor %}</div>{% endif %}
{% if s.pubs %}<ul class="student-pubs">{% for p in s.pubs %}<li><a href="{{ p.url | relative_url }}">{{ p.title }}</a>{% if p.status %} ({{ p.status }}, <em>{{ p.venue }}</em>){% else %}, <em>{{ p.venue }}</em>, {{ p.year }}{% endif %}</li>{% endfor %}</ul>{% endif %}
</div>
{%- endfor %}
</div>

## Former PhD students

<div class="student-grid">
{%- for s in former %}
<div class="student-card">
<div class="student-name">{% if s.website %}<a href="{{ s.website }}">{{ s.name }}</a>{% else %}{{ s.name }}{% endif %}{% if s.website_label %} <span class="student-note">({{ s.website_label }})</span>{% endif %}</div>
<div class="student-meta">PhD, {{ s.university }}, {{ s.year }}</div>
<div class="student-thesis">{{ s.thesis }}</div>
<div class="student-position"><i class="fa-solid fa-briefcase"></i> {{ s.position }}</div>
{% if s.pubs %}<div class="student-pubs-head">Selected publications</div>
<ul class="student-pubs">{% for p in s.pubs %}<li><a href="{{ p.url | relative_url }}">{{ p.title }}</a>{% if p.status %} ({{ p.status }}, <em>{{ p.venue }}</em>){% else %}, <em>{{ p.venue }}</em>, {{ p.year }}{% endif %}</li>{% endfor %}</ul>{% endif %}
</div>
{%- endfor %}
</div>
