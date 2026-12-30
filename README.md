# Nikola Topalov

[![GitHub Pro](assets/github-pro.svg)](https://docs.github.com/en/get-started/learning-about-github/githubs-plans#github-pro) [![Developer Program Member](assets/developer-program.svg)](https://docs.github.com/en/integrations/concepts/github-developer-program)

**I build search engines and test distributed systems.** I study software engineering at Sofia University, where I taught projective geometry. During my SAP Labs Bulgaria internship, I worked with cXML documents on the Business Network support team.

[Portfolio](https://nikolatopalov.com/) · [Résumé](https://nikolatopalov.com/resume/) · [Lebenslauf](https://nikolatopalov.com/de/resume/) · [LinkedIn](https://www.linkedin.com/in/nikola-topalov/) · [Email](mailto:nikolatopalov10@gmail.com)

## Selected work

| Project | Try it in your browser |
| --- | --- |
| [Parallax](https://github.com/NikolaT24/Parallax) · TypeScript | [Move one read](https://nikolatopalov.com/work/parallax/#experiment) to see when two conflicting replies can both be correct. [Replay both Kubernetes traces](https://github.com/NikolaT24/Parallax#same-recorder-different-routing). |
| [Paper Trail](https://github.com/NikolaT24/Paper-Trail) · Python | [Compare two search rankings](https://nikolatopalov.com/work/paper-trail/#contracts). On 7,665 UK tenders, reranking fixed 126 wrong first matches and introduced 19 new errors. |
| [Keyframe](https://github.com/NikolaT24/Keyframe) · Kubernetes | [Rotate a credential](https://nikolatopalov.com/work/keyframe/#experiment). All three pods have the new file. Why does one still fail to sign in? |
| [Workflow Badge Check](https://github.com/NikolaT24/workflow-badge-check) · GitHub Actions | [Inspect a profile audit](https://github.com/NikolaT24/NikolaT24/actions/workflows/check-badges.yml). A green badge can belong to an older commit. My Action compares the latest push run with the branch head and links to both. |
| [AccentMirror](https://github.com/NikolaT24/AccentMirror) · Web Audio | [Hear your English intonation in Bulgarian](https://nikolatopalov.com/accentmirror/#studio). Audio stays on your device. [How scoring works](https://github.com/NikolaT24/AccentMirror#reading-the-percentages). |
| [Geometry Lab](https://github.com/NikolaT24/Geometry-Java-Project) · Java 17 | [Add a point to the convex hull](https://nikolatopalov.com/work/geometry-engine/#hull-plot). Can you increase its area without changing the number of vertices? |

[Group bookings in C++](https://nikolatopalov.com/work/eventy/#demo) · [Retail forecasts](https://nikolatopalov.com/work/data-mining/#case-evidence) · [Card editor](https://github.com/NikolaT24/Greeting-Cards-WEB#try-a-card)

<details>
<summary>Run five experiments in GitHub Codespaces</summary>

Choose a project, create a Codespace and run the command in its terminal after setup. These examples fit on a two-core machine. They use your own Codespaces allowance. Stop the workspace when you finish and delete it to release its storage.

| Open in Codespaces | First command | What to look for |
| --- | --- | --- |
| [Parallax](https://codespaces.new/NikolaT24/Parallax) | `npm run replay` | Routing one read to the primary changes the minimum cost from 1 to 0. |
| [Paper Trail](https://codespaces.new/NikolaT24/Paper-Trail) | `npm run demo` | Withholding the signed receipt makes the investigator withdraw its answer. |
| [Keyframe](https://codespaces.new/NikolaT24/Keyframe) | `node cli.mjs poll 4` | Look for two schedules with the same file delivery and different login outcomes. |
| [Workflow Badge Check](https://codespaces.new/NikolaT24/workflow-badge-check) | `python3 demo.py` | A synthetic push skips the build. The branch moves while the passing run stays put. |
| [Geometry Lab](https://codespaces.new/NikolaT24/Geometry-Java-Project) | `java -jar target/geometry-lab-1.0.0.jar` | Check the area and centroid of the five-point hull. |

</details>

## Experiments

<details>
<summary>Paper Trail · Find a contract and check a disputed delivery</summary>

I indexed 18,760 UK public procurement descriptions and trained a model to reorder the top 20 BM25 results. Across 7,665 held-out tender titles, it fixed 126 first-place errors and introduced 19. That put the right award first **107 more times**, raising accuracy from 61.04% to 62.44%.

[Inspect a win and a miss](https://nikolatopalov.com/work/paper-trail/#contracts) · [Reproduce the benchmark](https://github.com/NikolaT24/Paper-Trail/tree/main/benchmark)

### Can you confirm the delivery?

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

</details>

<details>
<summary>Retail · When does counting invoices beat gradient boosting?</summary>

A retailer can contact **511 of 2,559 customers**. Who should make the list? I used 541,909 invoice lines from UCI Online Retail to predict repeat purchases within 30 days. Gradient boosting ranked buyers best overall by ROC AUC (0.705). At 511 contacts, though, sorting by invoice count found **396** repeat buyers, compared with **375** for boosting.

At **895 contacts**, boosting wins **591 to 580**. Each bar shows how many more repeat buyers one method found than the other.

[![Extra repeat buyers found by boosting versus purchase frequency across ten list sizes. Frequency leads by 21 at 511 customers. Boosting leads by 11 at 895.](https://raw.githubusercontent.com/NikolaT24/NikolaT24/output/repeat-buyers.svg)](https://nikolatopalov.com/work/data-mining/#case-evidence)

[Change the list size](https://nikolatopalov.com/work/data-mining/#case-evidence) · [Inspect all ten results](https://github.com/NikolaT24/Data-Mining/blob/d519a4a23eb0ecb290f69d93d8f8a02058c7f1b7/repurchase/results.json) · [Reproduce the forecast](https://github.com/NikolaT24/Data-Mining/tree/main/repurchase)

</details>

<details>
<summary>Classification · Which 4,000 cases should a team review?</summary>

I scored **24,000 synthetic cases** with logistic regression using out-of-fold predictions from five folds. A review team can examine 4,000 cases. Which of the three cutoffs catches the most positives within that limit?

[![At 0.50, 6,309 reviews catch 2,686 positives. At 0.70, 3,740 catch 2,200. At 0.90, 1,440 catch 1,193. Open the notebook.](assets/review-budget.svg)](https://github.com/NikolaT24/NikolaT24/blob/main/lab/review-budget.ipynb)

<details>
<summary><strong>Compare the best cutoff with a ranked queue</strong></summary>

**0.70** catches 2,200 positives and leaves 260 slots unused. Reviewing the 4,000 highest scores catches **2,263** on the same predictions. Those extra 260 reviews yield **63 more positives** and **197 more false alarms**.

A ranked queue fixes the workload. Its yield depends on the data. The 6,000 held-out rows were excluded from this comparison.

</details>

[Adjust the review limit in Colab](https://colab.research.google.com/github/NikolaT24/NikolaT24/blob/main/lab/review-budget.ipynb) · [Read the notebook](https://github.com/NikolaT24/NikolaT24/blob/main/lab/review-budget.ipynb) · [Reproduce the baseline](https://github.com/NikolaT24/Data-Mining#reproduce-the-benchmark)

</details>

<details>
<summary>Geometry · How do straight lines draw a Bézier curve?</summary>

I write and review articles for *Mathematics Plus*. Here’s a construction you can try with a ruler.

Connect four points in order. Mark the same fraction of the way along each segment, then connect the three marks. Repeat until one point remains. Vary that fraction from zero to one and the point traces a cubic Bézier curve.

[![Three blue points on the control polygon become two mint points. The gold point between them traces the cubic Bézier curve.](https://raw.githubusercontent.com/NikolaT24/NikolaT24/output/bezier.svg)](https://github.com/NikolaT24/Interactive-Bezier-Curve-Visualizer#trace-the-cubic)

<details>
<summary><strong>Move one interior control point 80 pixels right. How far does the gold point move at t = ½?</strong></summary>

**30 pixels right.** At the midpoint of the parameter range, the four control points carry weights of ⅛, ⅜, ⅜ and ⅛. Either interior point contributes ⅜ of its displacement. Moving an endpoint by the same amount shifts the gold point by just 10 pixels.

[Check the calculation](https://github.com/NikolaT24/Interactive-Bezier-Curve-Visualizer#check-the-calculation) · [Read the animation code](https://github.com/NikolaT24/NikolaT24/blob/main/lab/animate.py)

</details>

[Try Bézier subdivision](https://github.com/NikolaT24/Interactive-Bezier-Curve-Visualizer) · [Fractal drawings](https://github.com/NikolaT24/Fractals) · [Projective geometry](https://github.com/NikolaT24/Geometry) · [Plane geometry calculator](https://github.com/NikolaT24/Geometry-Tool-Project)

</details>

<details>
<summary>Build and test status by project</summary>

Click a badge to inspect its workflow. A passing run can belong to an earlier commit. My [badge checker](https://github.com/NikolaT24/NikolaT24/blob/main/lab/badges.md) uses the GitHub API to match each run to the current commit on `main`.

| Project | Push checks on `main` |
| --- | --- |
| **[AccentMirror](https://github.com/NikolaT24/AccentMirror)** | [![AccentMirror • Studio checks](https://github.com/NikolaT24/AccentMirror/actions/workflows/checks.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/AccentMirror/actions/workflows/checks.yml) |
| **[Parallax](https://github.com/NikolaT24/Parallax)** | [![Parallax • Check Parallax](https://github.com/NikolaT24/Parallax/actions/workflows/ci.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/Parallax/actions/workflows/ci.yml) |
| **[Keyframe](https://github.com/NikolaT24/Keyframe)** | [![Keyframe • Keyframe cluster experiment](https://github.com/NikolaT24/Keyframe/actions/workflows/keyframe.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/Keyframe/actions/workflows/keyframe.yml) |
| **[Paper Trail](https://github.com/NikolaT24/Paper-Trail)** | [![Paper Trail • Verify Paper Trail](https://github.com/NikolaT24/Paper-Trail/actions/workflows/test.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/Paper-Trail/actions/workflows/test.yml) |
| **[Paper Trail](https://github.com/NikolaT24/Paper-Trail)** | [![Paper Trail • Check procurement retrieval](https://github.com/NikolaT24/Paper-Trail/actions/workflows/retrieval.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/Paper-Trail/actions/workflows/retrieval.yml) |
| **[Eventy](https://github.com/NikolaT24/Eventy_OOP_Practicum)** | [![Eventy • Reservations and saved sessions](https://github.com/NikolaT24/Eventy_OOP_Practicum/actions/workflows/verify.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/Eventy_OOP_Practicum/actions/workflows/verify.yml) |
| **[Data Mining](https://github.com/NikolaT24/Data-Mining)** | [![Data Mining • Exercises and forecasting baseline](https://github.com/NikolaT24/Data-Mining/actions/workflows/verify.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/Data-Mining/actions/workflows/verify.yml) |
| **[Greeting Cards](https://github.com/NikolaT24/Greeting-Cards-WEB)** | [![Greeting Cards • Verify greeting cards](https://github.com/NikolaT24/Greeting-Cards-WEB/actions/workflows/verify.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/Greeting-Cards-WEB/actions/workflows/verify.yml) |
| **[LayerChain](https://github.com/NikolaT24/Computer-Networks)** | [![LayerChain • Test packet round trips](https://github.com/NikolaT24/Computer-Networks/actions/workflows/verify.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/Computer-Networks/actions/workflows/verify.yml) |
| **[Geometry Lab](https://github.com/NikolaT24/Geometry-Java-Project)** | [![Geometry Lab • Verify Geometry Lab](https://github.com/NikolaT24/Geometry-Java-Project/actions/workflows/verify.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/Geometry-Java-Project/actions/workflows/verify.yml) |
| **[Projective geometry](https://github.com/NikolaT24/Geometry)** | [![Projective geometry • Check projection, inversion and quaternion tools](https://github.com/NikolaT24/Geometry/actions/workflows/verify.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/Geometry/actions/workflows/verify.yml) |
| **[Plane geometry](https://github.com/NikolaT24/Geometry-Tool-Project)** | [![Plane geometry • Check the geometry calculator](https://github.com/NikolaT24/Geometry-Tool-Project/actions/workflows/verify.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/Geometry-Tool-Project/actions/workflows/verify.yml) |
| **[Bézier subdivision](https://github.com/NikolaT24/Interactive-Bezier-Curve-Visualizer)** | [![Bézier subdivision • Check canvas interactions](https://github.com/NikolaT24/Interactive-Bezier-Curve-Visualizer/actions/workflows/verify.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/Interactive-Bezier-Curve-Visualizer/actions/workflows/verify.yml) |
| **[Fractals](https://github.com/NikolaT24/Fractals)** | [![Fractals • Check canvas interactions](https://github.com/NikolaT24/Fractals/actions/workflows/verify.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/Fractals/actions/workflows/verify.yml) |
| **[Cauchy problem](https://github.com/NikolaT24/Differential-Equations-Project)** | [![Cauchy problem • Compare ode45 with the exact solution](https://github.com/NikolaT24/Differential-Equations-Project/actions/workflows/verify.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/Differential-Equations-Project/actions/workflows/verify.yml) |
| **[LaTeX experiments](https://github.com/NikolaT24/TeX-Projects)** | [![LaTeX experiments • Build both LaTeX examples](https://github.com/NikolaT24/TeX-Projects/actions/workflows/verify.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/TeX-Projects/actions/workflows/verify.yml) |
| **[Attendance sheet](https://github.com/NikolaT24/Attendance-List)** | [![Attendance sheet • Build the attendance sheet](https://github.com/NikolaT24/Attendance-List/actions/workflows/verify.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/Attendance-List/actions/workflows/verify.yml) |
| **[Portfolio](https://github.com/NikolaT24/nikola-topalov-portfolio)** | [![Portfolio • Check portfolio](https://github.com/NikolaT24/nikola-topalov-portfolio/actions/workflows/ci.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/nikola-topalov-portfolio/actions/workflows/ci.yml) |
| **[Workflow Badge Check](https://github.com/NikolaT24/workflow-badge-check)** | [![Workflow Badge Check • Tests](https://github.com/NikolaT24/workflow-badge-check/actions/workflows/ci.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/workflow-badge-check/actions/workflows/ci.yml) |
| **[Profile](https://github.com/NikolaT24/NikolaT24)** | [![Profile • Verify profile experiments](https://github.com/NikolaT24/NikolaT24/actions/workflows/review-budget.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/NikolaT24/actions/workflows/review-budget.yml) |
| **[Profile](https://github.com/NikolaT24/NikolaT24)** | [![Profile • generate animation](https://github.com/NikolaT24/NikolaT24/actions/workflows/main.yml/badge.svg?branch=main&event=push)](https://github.com/NikolaT24/NikolaT24/actions/workflows/main.yml) |

</details>

<details>
<summary>Contribution history and animation source</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/NikolaT24/NikolaT24/output/github-contribution-grid-snake-dark.svg">
  <img alt="Animated GitHub contribution graph" src="https://raw.githubusercontent.com/NikolaT24/NikolaT24/output/github-contribution-grid-snake.svg">
</picture>

<details>
<summary>How the animations are built and tested</summary>

[GitHub Actions](https://github.com/NikolaT24/NikolaT24/actions/workflows/main.yml) updates the snake from my contribution history daily and on pushes to `main`. The same workflow renders the two experiments from fixed inputs so you can reproduce them.

- [Retail chart](https://github.com/NikolaT24/NikolaT24/blob/main/lab/retail.csv) · The ten list sizes and buyer counts come from the held-out test period in the [retail experiment](https://github.com/NikolaT24/Data-Mining/tree/d519a4a23eb0ecb290f69d93d8f8a02058c7f1b7/repurchase).
- [Bézier construction](https://github.com/NikolaT24/Interactive-Bezier-Curve-Visualizer/blob/5b36223dbc700abb995182b592b7f8097a345e1d/bezier-subdivision.html) · The animation uses the editor’s four control points. The tests compare all 121 frames with the Bernstein polynomial.

Rebuild both charts from the [profile repository](https://github.com/NikolaT24/NikolaT24) with Python 3 and the standard library.

```sh
python3 lab/test_animate.py
python3 lab/animate.py dist
```

[Animation tests](https://github.com/NikolaT24/NikolaT24/blob/main/lab/test_animate.py) · [Notebook checks](https://github.com/NikolaT24/NikolaT24/actions/workflows/review-budget.yml) · [Generated SVGs](https://github.com/NikolaT24/NikolaT24/tree/output)

</details>

</details>
