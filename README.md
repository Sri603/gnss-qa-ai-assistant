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

## How to Run
```bash
pip install -r requirements.txt
export GEMINI_API_KEY="your_api_key_here"   # Optional: omit for offline summary
python gnss_qa_pipeline.py
