---
title: "Fuzzy Knowledge Representation and Explainable AI"
project_id: fuzzy-xai
areas: ["neuro-symbolic"]
status: active
draft: false
weight: 1
summary: "Using fuzzy rules to represent machine-learning decisions in a human-understandable form."
---

Using fuzzy rules to represent machine-learning decisions in a human-understandable form.

## Background and objectives

A useful classifier should make accurate predictions while allowing people to understand which characteristics of an input are relevant to its decisions. When observations arrive sequentially and the classification environment changes over time, the model also needs to update its knowledge.

## Research approach

Fuzzy sets quantify imprecise linguistic concepts, such as “large” and “small.” Fuzzy if–then rules combine antecedent conditions describing input characteristics with consequents associated with classification.

Our online-classification studies use predefined antecedent fuzzy sets and learn numerical consequent parameters from sequentially arriving observations. This provides a way to retain a linguistic representation of conditions while adapting the classifier to data.

{{< figure src="images/research/fuzzy-rules.webp" alt="Example of fuzzy rules" caption="Example of fuzzy rules" >}}

## Published research results

A 2023 study examined linguistic explanations of online classification using confidence-weighted learning. In 2024, we investigated an extension of binary online fuzzy classifiers to multi-class classification and evaluated it on synthetic dynamic data and benchmark datasets ([FUZZ-IEEE paper](https://doi.org/10.1109/FUZZ-IEEE60900.2024.10612027); [public preprint](https://arxiv.org/abs/2602.14375)).

These studies connect data-driven learning with human-understandable knowledge representation.
