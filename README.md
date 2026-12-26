# GNSS Survey QA & AI Report Generator

An automated workflow that validates GNSS field survey logs against engineering tolerances, flags positioning anomalies, generates a structured AI troubleshooting report using the Gemini API, and outputs a QGIS-ready verification layer.

## Why I Built This
Reviewing raw GNSS survey logs for multipath spikes, float solutions, and low satellite counts is time-consuming. This project demonstrates how **rule-based QA + AI automation** can streamline field-to-office positioning workflows.

## Workflow
1. **Input:** Raw survey log (`data/sample_gnss_log.csv`) with coordinates, fix status, satellites, HDOP, and accuracy metrics.
2. **Automated QA Checks:** `gnss_qa_pipeline.py` flags any point violating thresholds (`RTK_FIX`, ≥8 satellites, HDOP ≤2.0, H-Acc ≤0.05 m, V-Acc ≤0.08 m).
3. **AI Engineering Report:** Sends flagged anomalies to the Gemini API (`gemini-3.8-flash`) to generate `output/qa_report.md` with likely causes and recommended next actions.
4. **Spatial Verification:** Loads `output/flagged_points.csv` into **QGIS** to visually inspect passed vs. failed points on a map.

## QGIS Verification Output
![QGIS QA Verification Map](screenshots/qgis_qa_map.png)

## Sample AI QA Report Preview
- **Total Points:** 12 | **Passed:** 8 (66.7%) | **Failed:** 4 (33.3%)

| Point ID | Timestamp (UTC) | Fix Status | Sats / HDOP | Accuracies (H / V) | Likely Field Cause |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **P004** | 09:04:30 | `RTK_FLOAT` | 9 / 1.8 | 0.185 m / 0.310 m | Correction Link Disruption / Latency |
| **P006** | 09:07:30 | `RTK_FIX` | 7 / 2.6 | 0.092 m / 0.145 m | Partial Overhead Obstruction |
| **P008** | 09:10:30 | `SINGLE` | 5 / 3.4 | 1.420 m / 2.150 m | Severe Sky Obstruction & Datalink Loss |
| **P010** | 09:13:30 | `RTK_FIX` | 13 / 2.2 | 0.068 m / 0.110 m | Multipath & Poor Constellation Geometry |

See the full report in [`output/qa_report.md`](output/qa_report.md).

## How to Run
```bash
pip install -r requirements.txt
export GEMINI_API_KEY="your_api_key_here"   # Optional: omit for offline summary
python gnss_qa_pipeline.py
