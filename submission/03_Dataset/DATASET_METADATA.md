# Dataset Documentation — Fake Product Reviews Dataset

## Overview
This dataset contains customer product reviews extracted from Amazon, specifically curated and labelled for fake/deceptive review detection research. It serves as the benchmark evaluation dataset for **ReviewGuard**.

* **Dataset Name:** Amazon Fake Reviews Dataset
* **Source Platform:** [Kaggle — mexwell/fake-reviews-dataset](https://www.kaggle.com/datasets/mexwell/fake-reviews-dataset)
* **File Format:** CSV (`reviews.csv`)
* **File Size:** ~15.1 MB uncompressed (4.8 MB compressed ZIP)
* **Total Instances:** 40,432 rows

---

## Dataset Schema

| Column Name | Data Type | Description | Values / Examples |
| :--- | :--- | :--- | :--- |
| `category` | String | Product category under which the item is listed | `Home_and_Kitchen_5`, `Sports_and_Outdoors_5`, `Electronics_5`, `Clothing_Shoes_and_Jewelry_5`, etc. |
| `rating` | Float | Numerical star rating assigned by reviewer | `1.0`, `2.0`, `3.0`, `4.0`, `5.0` |
| `label` | String | Ground-truth binary classification label | `CG` (Computer Generated / Synthetic / Fake) or `OR` (Original / Human-written / Real) |
| `text_` | String | Raw text manuscript of the customer review | Complete customer feedback text |

---

## Class Balance

The dataset features a balanced 50:50 distribution between deceptive and genuine reviews:
* **CG (Computer Generated / Fake):** 20,216 reviews (~50.0%)
* **OR (Original / Authentic):** 20,216 reviews (~50.0%)

This balanced class ratio ensures that models are evaluated on true discriminative capacity without suffering from severe majority class bias.

---

## Usage in ReviewGuard Pipeline
* Split into **80% Training (32,345 samples)** and **20% Testing (8,087 samples)** using stratified sampling.
* Binary Mapping:
  * `CG` $\rightarrow$ Class `1` (Fake)
  * `OR` $\rightarrow$ Class `0` (Real)
* Text subjected to lowercasing, regex cleaning, punctuation removal, NLTK stopword elimination, and WordNet Lemmatization before TF-IDF vectorization.
