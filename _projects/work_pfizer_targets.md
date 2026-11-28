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
  Prototyped the genetics pipelines, and co-led the team that built the cloud infrastructure, that Pfizer used to find and prioritize drug targets.
</div>

When I joined Pfizer's Internal Medicine Research Unit, genetics-based target discovery relied
on one-off analyses run by individual scientists on a high-performance computing (HPC) cluster.
Nothing reusable connected genome-wide association study (GWAS) evidence to functional genomics
to a target nomination. Over four years I prototyped that pipeline and handed it off to engineers to productionize. It combined
human genetic evidence (GWAS, exome-wide association studies, colocalization, and Mendelian
randomization) with functional genomics, so a risk locus could be followed to a ranked target with
genetic support for efficacy and selectivity. On the functional side we used single-cell chromatin
accessibility, expression and protein quantitative trait locus (eQTL and pQTL) data, and deep
learning predictions of variant function.

I also co-led the team that moved Pfizer's genomics analysis to Amazon Web Services (AWS). Along the way we
built GWAS and fine-mapping pipelines that scale, settled on one way to harmonize summary
statistics, and added support for new multi-omics datasets. The move involved teams from Internal
Medicine, Inflammation & Immunology, Statistics, and Machine Learning & Computational Sciences.

---

**Related:** [UK Biobank Pharma Proteomics Project]({{ '/projects/work_ukb_ppp/' | relative_url }}), the pQTL data behind some of the target ranking described above.
