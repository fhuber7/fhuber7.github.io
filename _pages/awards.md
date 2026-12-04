---
layout: page
title: awards
permalink: /awards/
description: Awards and rankings.
nav: true
nav_order: 4
---

{% comment %} Content lives in _data/awards.yml and _data/rankings.yml; styles in assets/css/main.scss. {% endcomment %}

## Awards

<div class="publications awards">
<ol class="bibliography">
{%- for a in site.data.awards %}
<li><div class="row">
<div class="col col-sm-2 abbr">{% if a.logo %}<img class="award-logo" src="{{ a.logo | relative_url }}" alt="{{ a.by }}">{% else %}<abbr class="badge rounded w-100">{{ a.badge }}</abbr>{% endif %}</div>
<div class="col-sm-10">
<div class="title">{{ a.title }} <span class="award-year">{{ a.year }}</span></div>
<div class="author">{{ a.by }}</div>
{% if a.detail %}<div class="periodical">{% if a.link %}<a href="{{ a.link | relative_url }}">{{ a.detail }}</a>{% else %}{{ a.detail }}{% endif %}</div>{% endif %}
</div>
</div></li>
{%- endfor %}
</ol>
</div>

## Rankings

<div class="publications rankings">
<ol class="bibliography">
{%- for r in site.data.rankings %}
<li><div class="row">
<div class="col col-sm-2 abbr"><abbr class="badge rounded w-100">{{ r.badge }}</abbr></div>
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
