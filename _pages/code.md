---
layout: page
title: code
permalink: /code/
description: Software packages and replication code.
nav: true
nav_order: 6
---

{% comment %}
  Content: _data/code.yml (R packages, replication code grouped by theme). Styles: assets/css/main.scss ("Code page").
  The section links reuse the CV page's .cv-toc style.
{% endcomment %}
{%- assign code = site.data.code -%}
{%- assign n_repl = 0 -%}{% for g in code.groups %}{% assign n_repl = n_repl | plus: g.entries.size %}{% endfor %}

<p class="code-lead">This page collects software packages and replication code for my research, written in R and Rcpp. The replication packages are self-contained and reproduce the main results of the corresponding paper on simulated data.</p>

<div class="code-note"><i class="fa-solid fa-circle-info" aria-hidden="true"></i><div>Note that these models are fairly complex and some knowledge of Bayesian econometrics / statistics is needed to understand the effect of priors. I do not offer any support for these codes. Although I try to keep them error-free, I can’t guarantee this — if you find an error, please contact me.</div></div>

<nav class="cv-toc" aria-label="Code sections">
<a href="#code-packages">R packages</a>{% for g in code.groups %}<a href="#code-group-{{ forloop.index }}">{{ g.title }}</a>{% endfor %}
</nav>

<h2 class="cv-section" id="code-packages"><i class="fa-brands fa-r-project" aria-hidden="true"></i>R packages</h2>
{%- for p in code.packages %}
<div class="code-card code-card-package">
<div class="code-meta"><span class="code-badge">{{ p.abbr }}</span><span class="code-year">{{ p.year }}</span></div>
<div class="code-name">{{ p.name }} <span class="code-tagline">{{ p.tagline }}</span></div>
<div class="code-with">with {{ p.with }}</div>
<div class="code-text">{{ p.text | markdownify | remove: '<p>' | remove: '</p>' | strip }}</div>
<div class="code-links">
<a class="code-btn code-btn-main" href="{{ p.cran }}"><i class="fa-brands fa-r-project" aria-hidden="true"></i> CRAN</a>
{% if p.vignette %}<a class="code-btn" href="{{ p.vignette }}"><i class="fa-solid fa-book" aria-hidden="true"></i> Vignette</a>{% endif %}
{% if p.repo %}<a class="code-btn" href="{{ p.repo }}"><i class="fa-brands fa-github" aria-hidden="true"></i> GitHub</a>{% endif %}
{% if p.bibkey %}<a class="code-btn" href="{{ '/publications/' | relative_url }}#{{ p.bibkey }}"><i class="fa-regular fa-file-lines" aria-hidden="true"></i> Paper</a>{% endif %}
{% if p.doi %}<a class="code-btn" href="https://doi.org/{{ p.doi }}">DOI</a>{% endif %}
</div>
</div>
{%- endfor %}

<h2 class="cv-section code-section-repl"><i class="fa-solid fa-code" aria-hidden="true"></i>Replication code <span class="cv-muted">({{ n_repl }} packages)</span></h2>
{%- for g in code.groups %}
<h3 class="code-group" id="code-group-{{ forloop.index }}"><i class="{{ g.icon }}" aria-hidden="true"></i>{{ g.title }}</h3>
<div class="code-grid">
{%- for e in g.entries %}
<div class="code-card">
<div class="code-meta"><span class="code-badge">{{ e.abbr }}</span><span class="code-year">{{ e.year }}{% if e.status %} · {{ e.status }}{% endif %}</span></div>
<div class="code-name">{{ e.name }}</div>
<div class="code-with">with {{ e.with }}</div>
<div class="code-text">{{ e.text | markdownify | remove: '<p>' | remove: '</p>' | strip }}</div>
<div class="code-links">
<a class="code-btn code-btn-main" href="{{ e.repo }}"><i class="fa-brands fa-github" aria-hidden="true"></i> Code</a>
{% if e.bibkey %}<a class="code-btn" href="{{ '/publications/' | relative_url }}#{{ e.bibkey }}"><i class="fa-regular fa-file-lines" aria-hidden="true"></i> Paper</a>{% endif %}
{% if e.doi %}<a class="code-btn" href="https://doi.org/{{ e.doi }}">DOI</a>{% endif %}
</div>
</div>
{%- endfor %}
</div>
{%- endfor %}
