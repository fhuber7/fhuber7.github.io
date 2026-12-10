---
layout: page
title: CV
permalink: /cv/
description:
nav: true
nav_order: 7
---

{% comment %}
  Content: _data/cv.yml (positions, education, roles, service, funding, talks), _data/awards.yml, Scholar totals from
  _data/citations.yml (bin/update_scholar_citations.py),
  _data/rankings.yml, papers.bib (selected = {true}) and _data/phd_students.yml, so the CV stays in step with the
  other pages. Timeline markup: _includes/cv_timeline.liquid. Styles: assets/css/main.scss ("CV page").
{% endcomment %}
{%- assign cv = site.data.cv -%}

<div class="cv-header">
<p class="cv-lead">{{ cv.lead }}</p>
<div class="cv-interests">{% for i in cv.interests %}<span class="interest-tag">{{ i }}</span>{% endfor %}</div>
<nav class="cv-toc" aria-label="CV sections">
<a href="#cv-positions">Positions</a><a href="#cv-education">Education</a><a href="#cv-editorial">Editorial</a><a href="#cv-affiliations">Affiliations</a><a href="#cv-service">Service</a><a href="#cv-awards">Awards</a><a href="#cv-rankings">Rankings</a><a href="#cv-publications">Publications</a><a href="#cv-funding">Funding</a><a href="#cv-supervision">Supervision</a><a href="#cv-talks">Talks</a>
</nav>
</div>

<h2 class="cv-section" id="cv-positions"><i class="fa-solid fa-building-columns" aria-hidden="true"></i>Academic positions</h2>
{% include cv_timeline.liquid entries=cv.positions %}

<h2 class="cv-section" id="cv-education"><i class="fa-solid fa-graduation-cap" aria-hidden="true"></i>Education</h2>
{% include cv_timeline.liquid entries=cv.education %}

<h2 class="cv-section" id="cv-editorial"><i class="fa-solid fa-pen-nib" aria-hidden="true"></i>Editorial roles</h2>
{% include cv_timeline.liquid entries=cv.editorial %}

<h2 class="cv-section" id="cv-affiliations"><i class="fa-solid fa-handshake" aria-hidden="true"></i>Affiliations and advisory roles</h2>
{% include cv_timeline.liquid entries=cv.affiliations %}

<h2 class="cv-section" id="cv-service"><i class="fa-solid fa-people-group" aria-hidden="true"></i>Commissions of trust</h2>
{% include cv_timeline.liquid entries=cv.service %}

<h2 class="cv-section" id="cv-awards"><i class="fa-solid fa-award" aria-hidden="true"></i>Awards and honors</h2>
{%- assign awards = site.data.awards | sort: "year" | reverse %}
<ol class="cv-timeline">
{%- for a in awards %}
<li class="cv-item">
<div class="cv-date">{{ a.year | replace: "–", "&thinsp;–&thinsp;" }}</div>
<div class="cv-body"><div class="cv-title">{{ a.title }}</div><div class="cv-org">{{ a.by }}</div></div>
</li>
{%- endfor %}
</ol>
<p class="cv-more">Logos and details on the <a href="{{ '/awards/' | relative_url }}">awards &amp; rankings</a> page.</p>

<h2 class="cv-section" id="cv-rankings"><i class="fa-solid fa-chart-line" aria-hidden="true"></i>Rankings and citations</h2>
{%- assign gs = site.data.citations.metadata.profile %}
<div class="cv-rank-group">
<div class="cv-rank-source"><a href="https://scholar.google.com/citations?user={{ site.data.socials.scholar_userid }}">Google Scholar</a><span>{{ site.data.citations.metadata.last_updated | date: "%B %Y" }}</span></div>
<div class="rank-tiles">
<div class="rank-tile stat-tile"><span class="rank-number">{{ gs.citations_display }}</span><span class="rank-label">Citations</span></div>
<div class="rank-tile stat-tile"><span class="rank-number">{{ gs.citations_recent_display }}</span><span class="rank-label">Citations since {{ gs.recent_since }}</span></div>
<div class="rank-tile stat-tile"><span class="rank-number">{{ gs.h_index }}</span><span class="rank-label">h-index</span></div>
<div class="rank-tile stat-tile"><span class="rank-number">{{ gs.i10_index }}</span><span class="rank-label">i10-index</span></div>
</div>
</div>
{%- for r in site.data.rankings %}
<div class="cv-rank-group">
<div class="cv-rank-source"><a href="{{ r.url }}">{{ r.source }}</a>{% if r.as_of %}<span>{{ r.as_of }}</span>{% endif %}</div>
<div class="rank-tiles">
{%- for k in r.ranks %}
{% if k.url %}<a class="rank-tile" href="{{ k.url }}">{% else %}<div class="rank-tile">{% endif %}<span class="rank-number">{{ k.rank }}</span><span class="rank-label">{{ k.label }}</span>{% if k.url %}</a>{% else %}</div>{% endif %}
{%- endfor %}
</div>
</div>
{%- endfor %}

<h2 class="cv-section" id="cv-publications"><i class="fa-solid fa-book-open" aria-hidden="true"></i>Top 10 publications</h2>
{% include selected_papers.liquid %}
<p class="cv-more">The full list is on the <a href="{{ '/publications/' | relative_url }}">publications</a> page.</p>

<h2 class="cv-section" id="cv-funding"><i class="fa-solid fa-coins" aria-hidden="true"></i>Third-party projects</h2>
<ol class="cv-timeline">
{%- for p in cv.funding %}
<li class="cv-item{% if p.ongoing %} cv-current{% endif %}">
<div class="cv-date">{{ p.from }}&thinsp;–&thinsp;{{ p.to }}</div>
<div class="cv-body">
<div class="cv-title">{{ p.title }}</div>
<div class="cv-org"><span class="project-sum">{{ p.amount }}</span> · {{ p.role }} · {{ p.funder }}{% if p.ongoing %} · <span class="cv-ongoing">ongoing</span>{% endif %}</div>
</div>
</li>
{%- endfor %}
</ol>
<p class="cv-more">Abstracts and project publications on the <a href="{{ '/research/' | relative_url }}">funding</a> page.</p>

<h2 class="cv-section" id="cv-supervision"><i class="fa-solid fa-user-graduate" aria-hidden="true"></i>Doctoral supervision</h2>
{%- assign current = site.data.phd_students | where: "status", "current" %}
{%- assign former = site.data.phd_students | where: "status", "former" %}
<p class="cv-current-students"><span>Current</span>{% for s in current %}{{ s.name }}{% unless forloop.last %}, {% endunless %}{% endfor %}</p>
<ol class="cv-timeline">
{%- for s in former %}
<li class="cv-item">
<div class="cv-date">{% if s.since %}{{ s.since }}&thinsp;–&thinsp;{% endif %}{{ s.year }}</div>
<div class="cv-body">
<div class="cv-title">{% if s.website %}<a href="{{ s.website }}">{{ s.name }}</a>{% else %}{{ s.name }}{% endif %} <span class="cv-muted">· PhD, {{ s.university }}</span></div>
<div class="cv-org">{{ s.position }}</div>
</div>
</li>
{%- endfor %}
</ol>
<p class="cv-more">Theses, research interests and joint work on the <a href="{{ '/phd-students/' | relative_url }}">PhD students</a> page.</p>

<h2 class="cv-section" id="cv-talks"><i class="fa-solid fa-microphone" aria-hidden="true"></i>Selected talks <span class="cv-muted">(last five years)</span></h2>
<ol class="cv-timeline">
{%- for y in cv.talks %}
<li class="cv-item">
<div class="cv-date">{{ y.year }}</div>
<div class="cv-body">
{%- for t in y.items %}
<div class="cv-talk"><div class="cv-title">{{ t.title }}</div><div class="cv-org">{% for v in t.venues %}{{ v | markdownify | remove: '<p>' | remove: '</p>' | strip }}{% unless forloop.last %}; {% endunless %}{% endfor %}</div></div>
{%- endfor %}
</div>
</li>
{%- endfor %}
</ol>
