---
title: "Mathematical Optimization for Machine Learning"
project_id: optimization-ml
areas: ["optimization","neuro-symbolic"]
status: active
draft: false
weight: 6
summary: "Studying objective functions and optimization algorithms for classifier learning and clustering."
---

Studying objective functions and optimization algorithms for classifier learning and clustering.

## Background and objectives

Machine-learning performance depends on the design of objective functions and the algorithms used to optimize them. This project studies mathematical models and optimization methods that account for interpretability and robustness to outliers as well as predictive performance.

## Research approach

**Nearest-prototype classifier learning.** A classifier learns representative points for classes and assigns labels using proximity to those prototypes. Our 2025 study uses sequential second-order cone programming for margin maximization. It also includes a k-means clustering loss to encourage prototypes to represent densely populated data regions.

**Robust fuzzy clustering.** Squared distances in conventional fuzzy c-means can make clustering sensitive to outliers. Our 2024 study transforms these distances logarithmically, reformulates the optimization problem using convex analysis and develops an algorithm based on the convex-concave procedure.

{{< figure src="images/research/optimization-surface.webp" alt="Illustration of an objective function and search trajectory" caption="Illustration of an objective function and search trajectory" >}}

## Published research results

For nearest-prototype learning, we established a descent property of the revised algorithm and used numerical experiments to investigate its ability to address limitations of the earlier method ([2025 paper](https://doi.org/10.20965/jaciii.2025.p1565)). For robust fuzzy c-means, convex analysis provides a proof of algorithm convergence ([2024 paper](https://doi.org/10.1109/SCISISIS61014.2024.10760110)).

The project combines empirical evaluation with mathematical analysis of algorithmic properties.
