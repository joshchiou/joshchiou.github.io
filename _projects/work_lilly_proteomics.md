---
layout: page
title: Translational Proteomics for Obesity Clinical Trials
description: Large-scale proteomics in phase 2/3 obesity trials, including SURMOUNT-5.
img: assets/img/projects/work/lilly-proteomics.webp
img_credit: "Illustration with synthetic data"
img_tag: "Illustration · synthetic data"
figure: assets/img/projects/work/lilly-proteomics-labeled.webp
figure_wide: true
figure_alt: "Two illustrative plots drawn from synthetic data: protein change from baseline over time in two trial arms, and a volcano plot of log2 fold change against minus log10 FDR."
disclaimer: "This is a personal page. Views here are my own and do not represent those of my employer."
og_image: /assets/img/projects/og/lilly-proteomics.jpg
importance: 5
category: work
related_publications: false
---

<div class="project-tldr">
  <strong>TL;DR</strong>
  Using blood proteomics from clinical trials to figure out which protein changes come from obesity drugs themselves and which just follow the weight loss.
</div>

When a patient on an incretin receptor agonist loses weight, hundreds of plasma proteins change.
The challenge is identifying changes that are a direct result of the treatment, and those which
are tracking weight loss. Direct responses can give us clues into the biological mechanisms of
the treatment.

At Lilly, I apply large-scale proteomics (mainly Olink Explore HT and SomaScan 11k) to phase 2
and phase 3 trials in obesity and cardiometabolic disease. Most of the analysis follows
proteins over the course of a trial with longitudinal mixed models, then uses mediation analysis
with weight loss as the mediator to ask which protein changes are independent of weight loss,
and compares them across dose arms. I also build the pipelines, data models, and dashboards to
help biologists, clinicians, and leaders make decisions.

## SURMOUNT-5: tirzepatide versus semaglutide

SURMOUNT-5 compared tirzepatide with semaglutide, each at its maximum tolerated dose (10 or 15 mg;
1.7 or 2.4 mg), in adults with obesity without type 2 diabetes. Tirzepatide led to more weight
loss, so comparing the arms means separating protein changes that track weight loss from those
that don't. In exploratory analyses, tirzepatide was associated with different changes in the
plasma proteome than semaglutide. I presented this work in an oral session at the European
Association for the Study of Diabetes (EASD) annual meeting, EASD 2026 in Milan
([abstract](https://easddistribute.m-anage.com/from.storage?image=DRQMKAdip9FzW2MCANbX41tkQmjbrlQspmPo0v0BxT9lAgy13X6VS7zqtYA0Botg0)).

The analysis code is public on GitHub at
[EliLillyCo/surmount5-proteomics](https://github.com/EliLillyCo/surmount5-proteomics). An
interactive results dashboard at
[surmount5-proteomics.lilly.com](https://surmount5-proteomics.lilly.com) is open to peer
reviewers now and will be public after peer review.

---

**Related:** [UK Biobank Pharma Proteomics Project]({{ '/projects/work_ukb_ppp/' | relative_url }}), the population proteomics resource behind some of the methods described above.
