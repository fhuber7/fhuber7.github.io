---
layout: page
title: awards & rankings
permalink: /awards/
description: Awards and rankings.
nav: true
nav_order: 4
---

{% comment %} Content lives in _data/awards.yml and _data/rankings.yml; styles in assets/css/main.scss. {% endcomment %}

## Awards

<div class="award-grid">
{%- for a in site.data.awards %}
<div class="award-card">
<div class="award-logo">{% if a.logo %}<img src="{{ a.logo | relative_url }}" alt="{{ a.by }}" loading="lazy" style="height: {{ a.logo_height | default: 2.4 | times: 0.8 }}rem">{% else %}<abbr class="badge rounded">{{ a.badge }}</abbr>{% endif %}</div>
<div class="award-year">{{ a.year }}</div>
<div class="award-title">{{ a.title }}</div>
<div class="award-by">{{ a.by }}</div>
{% if a.detail %}<div class="award-detail">{% if a.link %}<a href="{{ a.link | relative_url }}">{{ a.detail }}</a>{% else %}{{ a.detail }}{% endif %}</div>{% endif %}
</div>
{%- endfor %}
</div>

## Rankings

<div class="publications rankings">
<ol class="bibliography">
{%- for r in site.data.rankings %}
<li><div class="row">
<div class="col col-sm-2 abbr">{% if r.logo %}<div class="award-logo ranking-logo"><img src="{{ r.logo | relative_url }}" alt="{{ r.source }}" loading="lazy" style="height: {{ r.logo_height | default: 2.4 }}rem"></div>{% else %}<abbr class="badge rounded w-100">{{ r.badge }}</abbr>{% endif %}</div>
<div class="col-sm-10">
<div class="title"><a href="{{ r.url }}">{{ r.source }}</a></div>
{% if r.as_of %}<div class="author">as of {{ r.as_of }}</div>{% endif %}
<div class="rank-tiles">
{%- for k in r.ranks %}
{% if k.url %}<a class="rank-tile" href="{{ k.url }}">{% else %}<div class="rank-tile">{% endif %}<span class="rank-number">{{ k.rank }}</span><span class="rank-label">{{ k.label }}</span>{% if k.url %}</a>{% else %}</div>{% endif %}
{%- endfor %}
</div>
</div>
</div></li>
{%- endfor %}
</ol>
</div>
