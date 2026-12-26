import os
import pandas as pd
from google import genai

# --- 1. QA THRESHOLDS (adjust per project spec) ---
MAX_HDOP = 2.0
MIN_SATELLITES = 8
MAX_H_ACC_M = 0.05   # 5 cm horizontal tolerance
MAX_V_ACC_M = 0.08   # 8 cm vertical tolerance

INPUT_CSV = "data/sample_gnss_log.csv"
OUTPUT_CSV = "output/flagged_points.csv"
OUTPUT_REPORT = "output/qa_report.md"


def evaluate_point(row):
    issues = []
    if row["fix_status"] != "RTK_FIX":
        issues.append(f"Fix={row['fix_status']}")
    if row["num_satellites"] < MIN_SATELLITES:
        issues.append(f"LowSats={row['num_satellites']}")
    if row["hdop"] > MAX_HDOP:
        issues.append(f"HighHDOP={row['hdop']}")
    if row["h_acc_m"] > MAX_H_ACC_M:
        issues.append(f"HAcc={row['h_acc_m']}m")
    if row["v_acc_m"] > MAX_V_ACC_M:
        issues.append(f"VAcc={row['v_acc_m']}m")
    return issues


def run_qa():
    os.makedirs("output", exist_ok=True)
    df = pd.read_csv(INPUT_CSV)

    # Flag each row
    df["issues_list"] = df.apply(evaluate_point, axis=1)
    df["qa_status"] = df["issues_list"].apply(lambda x: "PASS" if len(x) == 0 else "FAIL")
    df["qa_notes"] = df["issues_list"].apply(lambda x: "OK" if len(x) == 0 else "; ".join(x))
    df = df.drop(columns=["issues_list"])

    df.to_csv(OUTPUT_CSV, index=False)

    total = len(df)
    failed_df = df[df["qa_status"] == "FAIL"]
    passed = total - len(failed_df)

    # Summary payload for the AI report
    summary_text = (
        f"Total points: {total}\n"
        f"Passed: {passed}\n"
        f"Failed: {len(failed_df)}\n"
        f"Thresholds: Fix=RTK_FIX, Min Sats={MIN_SATELLITES}, Max HDOP={MAX_HDOP}, "
        f"Max H-Acc={MAX_H_ACC_M}m, Max V-Acc={MAX_V_ACC_M}m\n\n"
        f"Flagged Points:\n{failed_df.to_string(index=False)}"
    )

    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key:
        client = genai.Client(api_key=api_key)
        prompt = f"""
You are a senior GNSS positioning and QA engineer. Review the automated survey QA summary below and write a concise, professional Markdown Engineering QA Report containing:
1. Executive Summary (pass/fail rate and overall usability)
2. Table of Flagged Points with likely field causes (e.g., multipath, sky obstruction, loss of RTK corrections)
3. Recommended Next Actions (re-occupation, base station/correction check, post-processing)

Data:
{summary_text}
"""
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt,
        )
        report_md = response.text
    else:
        report_md = (
            "# GNSS Survey QA Report (Offline Summary)\n\n"
            f"```text\n{summary_text}\n```\n\n"
            "_Tip: Set the `GEMINI_API_KEY` environment variable to generate the full AI troubleshooting analysis._\n"
        )

    with open(OUTPUT_REPORT, "w", encoding="utf-8") as f:
        f.write(report_md)

    print(f"Done! {passed}/{total} passed.")
    print(f"Saved QGIS layer CSV -> {OUTPUT_CSV}")
    print(f"Saved QA report      -> {OUTPUT_REPORT}")


if __name__ == "__main__":
    run_qa()
