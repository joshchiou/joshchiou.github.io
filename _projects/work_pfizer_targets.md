---
layout: page
title: Genetics-Driven Target Discovery
description: Genetics and multi-omics pipelines for finding and validating drug targets at Pfizer.
img: assets/img/projects/work/pfizer-targets.webp
img_credit: "Illustration with synthetic data"
img_tag: "Illustration · synthetic data"
figure: assets/img/projects/work/pfizer-targets.webp
figure_alt: "Illustrative plots drawn from synthetic data: a genome-wide association signal followed to fine-mapped and colocalized signals."
og_image: /assets/img/projects/og/pfizer-targets.jpg
importance: 4
category: work
related_publications: false
---

<div class="project-tldr">
  <strong>TL;DR</strong>
  Partnered with colleagues to build a reusable workflow that starts with human genetics and uses functional genomics to screen and nominate drug targets.
</div>

When I joined Pfizer's Internal Medicine Research Unit, genetics-based target discovery relied
on one-off analyses run by individual scientists on a high-performance computing (HPC) cluster.
Over four years I partnered with colleagues to bring forward a reusable workflow that starts with
human genetics and screens candidate targets with functional genomics on the way to a target
nomination. The genetic evidence came from genome-wide association studies (GWAS), exome-wide
association studies, colocalization, and Mendelian randomization, so a risk locus could be
followed to a ranked target with genetic support for efficacy and selectivity. On the functional
side we used single-cell chromatin accessibility, expression and protein quantitative trait locus
(eQTL and pQTL) data, and deep learning predictions of variant function.

Along the way we built scalable GWAS and fine-mapping pipelines, adopted a single approach for
harmonizing summary statistics, and added support for new multi-omics datasets. The work involved
teams from Internal Medicine, Inflammation & Immunology, Statistics, and Machine Learning &
Computational Sciences.

---

**Related:** [UK Biobank Pharma Proteomics Project]({{ '/projects/work_ukb_ppp/' | relative_url }}), the pQTL data behind some of the target ranking described above.
