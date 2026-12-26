# GNSS Survey Quality Assurance Report

**Date:** 2026-12-20  
**Discipline:** Geodetic Positioning & QA  
**Dataset Evaluation:** Automated Survey Point Validation  

---

### 1. Executive Summary

A comprehensive quality control audit was performed on a dataset of **12 surveyed points**. 

* **Passed:** 8 points (66.7%)
* **Failed:** 4 points (33.3%)
* **Target Tolerances:** Fix = `RTK_FIX` | Min Sats $\ge 8$ | HDOP $\le 2.0$ | H-Acc $\le 0.05\,\text{m}$ | V-Acc $\le 0.08\,\text{m}$

**Overall Usability:** **Conditionally Unusable for High-Precision Engineering.**  
While 67% of the observations satisfy strict cadastral/engineering tolerances, the 33% failure rate along a 9-minute continuous survey window (09:04–09:13 UTC) indicates severe localized corridor degradation. The failed points cannot be incorporated into civil design, boundary determination, or machine control without corrective post-processing or targeted re-occupation.

---

### 2. Flagged Points and Root Cause Analysis

| Point ID | Timestamp (UTC) | Fix Status | Sats / HDOP | Accuracies (H / V) | Likely Field Cause |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **P004** | 09:04:30 | `RTK_FLOAT` | 9 / 1.8 | 0.185 m / 0.310 m | **Correction Link Disruption / Latency:** Ambiguity resolution failed despite acceptable satellite count (9) and geometry (HDOP 1.8), pointing to packet loss or elevated age of differential corrections (NTRIP/UHF). |
| **P006** | 09:07:30 | `RTK_FIX` | 7 / 2.6 | 0.092 m / 0.145 m | **Partial Overhead Obstruction:** Low satellite count (7) and elevated HDOP (2.6) indicate canopy or structural masking, preventing convergence to nominal precision despite maintaining an RTK fix. |
| **P008** | 09:10:30 | `SINGLE` | 5 / 3.4 | 1.420 m / 2.150 m | **Severe Sky Obstruction & Datalink Loss:** Satellite count dropped to 5 with autonomous-only positioning, consistent with traversing directly under dense canopy, an overpass, or a structural canyon, compounded by complete telemetry loss. |
| **P010** | 09:13:30 | `RTK_FIX` | 13 / 2.2 | 0.068 m / 0.110 m | **Multipath & Poor Constellation Geometry:** High satellite count (13) coupled with poor HDOP (2.2) and degraded precision suggests SV clustering in a narrow sky window and reflected pseudorange/carrier signals from adjacent vertical structures. |

---

### 3. Recommended Next Actions

1. **Perform Post-Processed Kinematic (PPK) Processing:**
   * Ingest rover raw observation data (RINEX) and base station logs into a baseline processing engine.
   * Attempt forward/backward bidirectional Kalman filtering on **P004**, **P006**, and **P010** to resolve fixed carrier-phase ambiguities and suppress telemetry-induced float states.
2. **Field Re-Occupation (Targeted):**
   * **P008** exhibits catastrophic degradation (5 SVs, single fix) and is fundamentally unrecoverable via PPK; it must be **re-surveyed**.
   * If PPK fails to bring **P004**, **P006**, or **P010** within the $H \le 0.05\,\text{m}$ / $V \le 0.08\,\text{m}$ thresholds, re-occupy them using total station traverses or offset measurements from verified control points.
3. **Base Station & Datalink Audit:**
   * Inspect the base-to-rover communication log between **09:04 and 09:11 UTC** to isolate whether radio frequency interference, cell modem dropouts, or high correction latency ($>2\,\text{s}$) triggered the transition to float/single states. Ensure the elevation mask at the base station is set to $10^\circ$–$15^\circ$.