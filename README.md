# Nikola Topalov

I study software engineering at Sofia University, where I’ve also taught projective geometry. I build tools that let you trace a decision back to the evidence.

[Portfolio](https://nikolatopalov.com/) · [Résumé](https://nikolatopalov.com/resume/) · [LinkedIn](https://www.linkedin.com/in/nikola-topalov/) · [Email](mailto:nikolatopalov10@gmail.com)

## Which number would you trust?

I built [Paper Trail](https://nikolatopalov.com/work/paper-trail/) to check invoice claims against their sources. In this synthetic case, a supplier says all 14 units arrived. **At 10:00 UTC, how many units can the warehouse confirm for PO-1042?**

[![Order PO-1042 requests 12 units. Invoice INV-204 bills 14 for PO-1042. Signed receipt GR-117 lists 14 for PO-1041. Open the 10:00 case.](assets/paper-trail.svg)](https://nikolatopalov.com/work/paper-trail/?compare=delivery-before&replay=en-hybrid#demo)

<details>
<summary><strong>12 units</strong></summary>

That’s what the buyer ordered. Comparing the order with the invoice explains the **€49** difference (two units at €24.50 each). Neither document confirms what arrived. [Trace the price difference](https://nikolatopalov.com/work/paper-trail/?compare=variance-after&replay=en-hybrid#demo).

</details>
<details>
<summary><strong>14 units</strong></summary>

Someone signed for 14 units. Check the last digit of the order number. Receipt **GR-117** belongs to **PO-1041**. [Inspect the records at 10:00](https://nikolatopalov.com/work/paper-trail/?compare=delivery-before&replay=en-hybrid#demo).

</details>
<details>
<summary><strong>We can’t tell yet</strong></summary>

Exactly. At **11:15**, the warehouse signs **GR-118** for **PO-1042**. It records 12 received and explicitly rules out the two extra units. Remove that receipt and the system should withdraw its answer.

[Read the supported finding](https://nikolatopalov.com/work/paper-trail/?compare=delivery-after&replay=en-hybrid#demo) · [Remove GR-118](https://nikolatopalov.com/work/paper-trail/?compare=delivery-after&replay=en-hybrid-withheld#demo)

</details>

**Replay the search** · [10:00](https://nikolatopalov.com/work/paper-trail/?compare=delivery-before&replay=en-hybrid#demo) → [11:15](https://nikolatopalov.com/work/paper-trail/?compare=delivery-after&replay=en-hybrid#demo) → [Withhold the receipt](https://nikolatopalov.com/work/paper-trail/?compare=delivery-after&replay=en-hybrid-withheld#demo)

<details>
<summary>How I tested retrieval and citations</summary>

“Were the two extra units delivered?” never mentions the invoice. I expanded English and German delivery questions with terms like *invoice* and *signed receipt* so both records can surface. Keyword search ranks word matches. Hybrid search also compares procurement concepts.

Both methods passed **[12/12 synthetic tests](https://nikolatopalov.com/work/paper-trail/#pt-eval-title)** on the same six records. In five cases, they returned the correct finding and cited both required documents. In the other seven, they explained why the evidence was insufficient and cited nothing.

The browser demo is deterministic. The local version also supports an optional language model. Its answers have to cite retrieved records and quote text that actually appears in them.

[Compare the searches](https://nikolatopalov.com/work/paper-trail/#translation) · [Test a citation](https://nikolatopalov.com/work/paper-trail/#citation-check) · [Download the source](https://nikolatopalov.com/downloads/paper-trail.zip)

</details>

## One model, 4,000 review slots

I used five-fold cross-validation to score **24,000 synthetic cases** with logistic regression. Which cutoff catches the most positives without exceeding the review limit?

[![At 0.50, 6,309 reviews catch 2,686 positives. At 0.70, 3,740 catch 2,200. At 0.90, 1,440 catch 1,193. Open the notebook.](assets/review-budget.svg)](https://github.com/NikolaT24/NikolaT24/blob/main/lab/review-budget.ipynb)

<details>
<summary><strong>Reveal the best of the three and a way to beat it</strong></summary>

**0.70** catches 2,200 positives and leaves 260 slots unused. Ranking the scores and reviewing the top 4,000 catches **2,263** on the same predictions. That’s **63 more positives** at the cost of **197 more false alarms**.

Ranking fixes the queue size. How many positives it catches depends on the data. I kept 6,000 rows aside for a separate evaluation.

</details>

[Run the interactive notebook in Colab](https://colab.research.google.com/github/NikolaT24/NikolaT24/blob/main/lab/review-budget.ipynb) · [Read the notebook](https://github.com/NikolaT24/NikolaT24/blob/main/lab/review-budget.ipynb) · [Reproduce the baseline](https://github.com/NikolaT24/Data-Mining#reproduce-the-benchmark)

## More experiments

| Project | Try it in your browser | Inspect the code |
| --- | --- | --- |
| [Geometry Lab](https://github.com/NikolaT24/Geometry-Java-Project) · Java 17 | [Add (5, 5), then (9, 9)](https://nikolatopalov.com/work/geometry-engine/#demo). Which point changes the hull? | [Boundary tests](https://github.com/NikolaT24/Geometry-Java-Project/blob/main/src/test/java/com/nikolat24/geometry/GeometryBoundaryTest.java) |
| [Eventy](https://github.com/NikolaT24/Eventy_OOP_Practicum) · C++23 | [Request A1 and C3](https://nikolatopalov.com/work/eventy/#demo). C3 is taken. Can you still book A1 alone? | [Reservation tests](https://github.com/NikolaT24/Eventy_OOP_Practicum/blob/main/tests/session.sh) |
| [Data Mining](https://github.com/NikolaT24/Data-Mining) · Python | [Step through K-means](https://nikolatopalov.com/work/data-mining/#demo). Watch the clusters settle. | [Model pipeline](https://github.com/NikolaT24/Data-Mining/blob/main/Practicum/Final-Project/mega-data-mining-suite.py) |

[Bézier subdivision](https://github.com/NikolaT24/Interactive-Bezier-Curve-Visualizer) · [Fractal drawings](https://github.com/NikolaT24/Fractals) · [Projective geometry](https://github.com/NikolaT24/Geometry)

## Experience

During my internship at SAP Labs Bulgaria, I worked with cXML documents and Jira and became familiar with SAP Joule. I also write and review articles for *Mathematics Plus*.

<details>
<summary>Contribution history</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/NikolaT24/NikolaT24/output/github-contribution-grid-snake-dark.svg">
  <img alt="Animated GitHub contribution graph" src="https://raw.githubusercontent.com/NikolaT24/NikolaT24/output/github-contribution-grid-snake.svg">
</picture>

</details>
