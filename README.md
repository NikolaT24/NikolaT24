# Nikola Topalov

I study software engineering at Sofia University. I build search tools that show which records support an answer, and test how well predictive models work when a team can review only a fraction of the results.

[Portfolio](https://nikolatopalov.com/) · [Résumé](https://nikolatopalov.com/resume/) · [Lebenslauf](https://nikolatopalov.com/de/resume/) · [LinkedIn](https://www.linkedin.com/in/nikola-topalov/) · [Email](mailto:nikolatopalov10@gmail.com)

## Two experiments you can reproduce

**Which award belongs to this tender?** I indexed 18,760 UK procurement descriptions. On 7,665 held-out titles, reranking the top 20 BM25 results with gradient boosting raised first-place accuracy from 61.04% to 62.44%. It corrected 126 mistakes and introduced 19. [Inspect a win and a miss](https://nikolatopalov.com/work/paper-trail/#contracts) · [Reproduce the benchmark](https://github.com/NikolaT24/Paper-Trail/tree/main/benchmark)

**Who would you put on a list of 511 customers?** I used 541,909 lines from UCI Online Retail to forecast repeat purchases. Gradient boosting ranked buyers best overall by ROC AUC (0.705). For a list of 511, sorting by invoice count found **396 returning buyers** against the model’s **375**. [Change the budget](https://nikolatopalov.com/work/data-mining/#case-evidence) · [Review the time split](https://github.com/NikolaT24/Data-Mining/tree/main/repurchase)

## Try a project

| Project | Engineering question | Try it |
| --- | --- | --- |
| [Paper Trail](https://github.com/NikolaT24/Paper-Trail) · Python, TypeScript, SQLite | When should an invoice search withdraw an answer? | [Remove the receipt](https://nikolatopalov.com/work/paper-trail/?compare=delivery-after&replay=en-hybrid-withheld#demo) |
| [Eventy](https://github.com/NikolaT24/Eventy_OOP_Practicum) · C++23 | Can a failed group booking leave every seat unchanged? | [Request A1 and C3](https://nikolatopalov.com/work/eventy/#demo) |
| [Geometry Lab](https://github.com/NikolaT24/Geometry-Java-Project) · Java 17 | Can moving one point double the area of a convex hull? | [Move the fourth point](https://nikolatopalov.com/work/geometry-engine/#hull-example) |
| [Data Mining](https://github.com/NikolaT24/Data-Mining) · Python | How does the classification threshold change what a team can review? | [Run the notebook](https://colab.research.google.com/github/NikolaT24/NikolaT24/blob/main/lab/review-budget.ipynb) |
| [Greeting Cards](https://github.com/NikolaT24/Greeting-Cards-WEB) · PHP, JavaScript | Can a saved design restore every sticker in the same position? | [Try the sample card](https://github.com/NikolaT24/Greeting-Cards-WEB#try-a-card) |

## Paper Trail · Which delivery can you confirm?

[Explore the case](https://nikolatopalov.com/work/paper-trail/) · [Browse the code](https://github.com/NikolaT24/Paper-Trail) · [Run it locally](https://github.com/NikolaT24/Paper-Trail#run-locally)

A supplier says all 14 units arrived. At **10:00 UTC**, how many units can the warehouse confirm for **PO-1042**? Open an answer below, or select the diagram to inspect the records.

[![Order PO-1042 requests 12 units. Invoice INV-204 bills 14 for PO-1042. Signed receipt GR-117 lists 14 for PO-1041.](assets/paper-trail.svg)](https://nikolatopalov.com/work/paper-trail/?compare=delivery-before&replay=en-hybrid#demo)

<details>
<summary><strong>12 units</strong></summary>

The order authorizes 12 units. Comparing it with the invoice explains the **€49** difference at €24.50 per unit. Neither document confirms what arrived. [Trace the price difference](https://nikolatopalov.com/work/paper-trail/?compare=variance-before&replay=en-hybrid#demo).

</details>

<details>
<summary><strong>14 units</strong></summary>

The signed receipt records 14 for **PO-1041**. The final digit matters. [Inspect the records at 10:00](https://nikolatopalov.com/work/paper-trail/?compare=delivery-before&replay=en-hybrid#demo).

</details>

<details>
<summary><strong>The quantity is still unknown</strong></summary>

Correct. At **11:15 UTC**, the warehouse signs **GR-118** for **PO-1042**. It confirms 12 units received and rules out the two extra units in this shipment. [Reveal the receipt](https://nikolatopalov.com/work/paper-trail/?compare=delivery-after&replay=en-hybrid#demo) or [withdraw it](https://nikolatopalov.com/work/paper-trail/?compare=delivery-after&replay=en-hybrid-withheld#demo) to see the finding change.

</details>

<details>
<summary>How I checked the answers and citations</summary>

I expanded English and German delivery questions with procurement terms so a query about delivery could retrieve both the invoice and the signed receipt. Keyword search scores word matches. Hybrid search adds a score for shared concepts.

Both methods passed [12/12 regression cases](https://nikolatopalov.com/work/paper-trail/#pt-eval-title) on six synthetic records. Five cases required a specific finding and both supporting document IDs. Seven required the system to explain what remained unknown and return no citations.

The local version also supports an optional language model. Its selection must match the required document IDs and quote the retrieved passages exactly. The retrieval tests run independently of the model.

[Compare the searches](https://nikolatopalov.com/work/paper-trail/#translation) · [Test a citation](https://nikolatopalov.com/work/paper-trail/#citation-check) · [Read the evaluation code](https://github.com/NikolaT24/Paper-Trail/blob/main/src/evidence/evaluation.ts)

</details>

## Classification lab · A limit of 4,000 reviews

I scored **24,000 synthetic cases** with logistic regression using out-of-fold predictions from five folds. A review team can examine 4,000 cases. Which of the three cutoffs catches the most positives within that limit?

[![At 0.50, 6,309 reviews catch 2,686 positives. At 0.70, 3,740 catch 2,200. At 0.90, 1,440 catch 1,193. Open the notebook.](assets/review-budget.svg)](https://github.com/NikolaT24/NikolaT24/blob/main/lab/review-budget.ipynb)

<details>
<summary><strong>Compare the best cutoff with a ranked queue</strong></summary>

**0.70** catches 2,200 positives and leaves 260 slots unused. Reviewing the 4,000 highest scores catches **2,263** on the same predictions. Those extra 260 reviews yield **63 more positives** and **197 more false alarms**.

A ranked queue fixes the workload. Its yield depends on the data. The 6,000 held-out rows were excluded from this comparison.

</details>

[Adjust the review limit in Colab](https://colab.research.google.com/github/NikolaT24/NikolaT24/blob/main/lab/review-budget.ipynb) · [Read the notebook](https://github.com/NikolaT24/NikolaT24/blob/main/lab/review-budget.ipynb) · [Reproduce the baseline](https://github.com/NikolaT24/Data-Mining#reproduce-the-benchmark)

## Geometry and teaching

I’ve taught projective geometry at Sofia University and write and review articles for *Mathematics Plus*. These projects turn constructions into experiments you can change and repeat.

[Bézier subdivision](https://github.com/NikolaT24/Interactive-Bezier-Curve-Visualizer) · [Fractal drawings](https://github.com/NikolaT24/Fractals) · [Projective geometry](https://github.com/NikolaT24/Geometry) · [Plane geometry calculator](https://github.com/NikolaT24/Geometry-Tool-Project)

## Industry experience

During my SAP Business Network support internship at SAP Labs Bulgaria, I worked with cXML documents and Jira and became familiar with SAP Joule.

<details>
<summary>Contribution history</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/NikolaT24/NikolaT24/output/github-contribution-grid-snake-dark.svg">
  <img alt="Animated GitHub contribution graph" src="https://raw.githubusercontent.com/NikolaT24/NikolaT24/output/github-contribution-grid-snake.svg">
</picture>

</details>
