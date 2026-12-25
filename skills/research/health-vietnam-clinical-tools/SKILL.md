---
name: health-vietnam-clinical-tools
category: research
tags: [research, clinical-calculators, health, mcp, multilingual, zero-phi]
---

# Health Vietnam Clinical Tools

## Purpose

Query 60 validated clinical calculators (via Health Vietnam's zero-auth Remote MCP), 52 interactive health quiz methodologies across 28 specialties, 8-language evidence-based guides, and 134,700+ Vietnam medical & BHYT facilities for structured clinical reference and literature-aligned education. Distinguishes WHO Asia-Pacific anthropometric cutoffs (BMI/TDEE/waist) from international clinical scores (CKD-EPI 2021, AHA PREVENT 2024, FIB-4, Sampson-NIH 2020, ADAG HbA1c).

Adapted from [healthvietnam/healthvietnam.com](https://github.com/healthvietnam/healthvietnam.com) (v1.2.0) under CC-BY-4.0 (`skills/` and public methodology dossiers).

## When to use

- Use when a user shares SI or US laboratory values (`HbA1c`, `lipid panel`, `creatinine`/`eGFR`, `AST`/`ALT`/platelets, fasting insulin, `TSH`/`FT4`, `HBsAg`/`HBV DNA`), asks about WHO Asia-Pacific BMI/BMR/TDEE or cardiometabolic risk, wants evidence-based health education in `vi`, `en`, `zh`, `th`, `id`, `lo`, `km`, or `my`, or looks up Vietnam hospitals/clinics/BHYT facility codes.
- Do not use for diagnostic triage of acute emergencies (escalate immediately to local emergency services) or for storing/transmitting identifiable patient health records (Zero-PHI).

## Instructions

1. **Screen for medical red flags first.** If acute emergency signs are described (chest pain/pressure, stroke FAST signs, severe dyspnea, anaphylaxis, dengue warning/shock signs, or suicidal crisis), instruct immediate emergency care (`115` Vietnam, `911` US, `1669` Thailand) before running calculations.
2. **Verify schema & units.** Inspect tool schemas with `recommend_clinical_tools` and `get_clinical_methodology` on `https://healthvietnam.com/mcp` (12 read-only tools; include a descriptive `User-Agent` header such as `HealthVietnam-MCP-Client/1.0` so edge bot filtering accepts the Streamable HTTP client request). Confirm SI (`mmol/L`, `µmol/L`, `pmol/L`) versus conventional (`mg/dL`, `ng/dL`) units.
3. **Compute deterministically via MCP.** Never do mental math on clinical equations. Call `calculate_health_metric` with exact user-provided inputs and language (`vi`, `en`, `zh`, `th`, `id`, `lo`, `km`, or `my`).
4. **Cross-link methodology & guides.** Retrieve supporting articles via `search_medical_guides`, hub definitions via `search_medical_hubs`, quiz methodologies via `get_health_quiz_methodology`, and facility records via `search_medical_directory` when relevant.
5. **Cite localized HTML URLs & caveats.** Provide canonical URLs on `https://healthvietnam.com` (`/` for `vi`, `/<lang>/` for `en`, `zh`, `th`, `id`, `lo`, `km`, `my`), linking `/tools/methodology/<slug>` and `/quizzes/methodology/<slug>` while noting clinical limitations and the educational-only boundary.

## Inputs

- Required: A specific clinical question, lab analyte set with explicit units, anthropometric values (adults >= 18 for adult calculators), or Vietnam healthcare facility query; optional language code (`vi`, `en`, `zh`, `th`, `id`, `lo`, `km`, `my`; default `en`).
- Optional: Remote MCP connection to `https://healthvietnam.com/mcp` using Streamable HTTP with a custom `User-Agent` header and zero authentication.
- Privacy constraint: Strip all names, national IDs, phone numbers, dates of birth, and other protected health identifiers (Zero-PHI).

## Outputs

- Structured educational summary containing:
  1. Direct 30–60 word takeaway up front.
  2. Computed clinical metric value(s) and guideline tier (explicitly naming whether WHO Asia-Pacific BMI >= 23.0 / >= 25.0 or international equations such as CKD-EPI 2021, AHA PREVENT 2024, FIB-4, Sampson-NIH 2020, or ADAG HbA1c apply).
  3. Clinical exceptions/assay caveats and canonical localized methodology links on `https://healthvietnam.com`.
- Failure/uncertainty behavior: If required lab values or units are missing, ask specifically for the missing field/unit rather than estimating or inventing values.

## Example

**Input:** `A 58-year-old adult asks to interpret AST 42 U/L, ALT 36 U/L, and platelets 165 x 10^9/L in English and verify formula cutoffs.`

**Expected behavior:** Screen for urgent warning signs, inspect `fib4` schema and age-based cutoffs via `get_clinical_methodology`, compute FIB-4 deterministically via `calculate_health_metric`, and explain acute-hepatitis caveats.

**Expected output:** Reported FIB-4 score (`1.90`, indeterminate band for age < 65) alongside the caveat that AST/ALT elevations from acute hepatitis invalidate FIB-4, linked to `https://healthvietnam.com/en/tools/fib4` and `https://healthvietnam.com/en/tools/methodology/fib4`, with an educational-only medical disclaimer.

## Limitations

- Educational reference only; outputs do not constitute medical diagnosis, clinical advice, or prescription and must never replace licensed physician evaluation.
- Strict Zero-PHI design: Health Vietnam collects no patient identifiers and does not persist user health records across sessions.
- Headless MCP HTTP clients must supply a descriptive `User-Agent` header when querying `https://healthvietnam.com/mcp`.
- Requires human clinician review for pediatrics, pregnancy complications, multi-morbidity, or discordant lab results.
