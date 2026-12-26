# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on five factual flags and company policy.

## Possible Strategies
Evaluate each catalog entry against the five facts using the company's fixed policy, adding only sections explicitly required by the evidence. Prioritize sections with direct fact dependencies over assumptions.

## Retrieved Lessons
- **Relocation support (e)** is required when `support_requested` is true (evidence: added in step 4, rewarded in R02/R13).
- **Remote access (f)** is required when `normally_remote` is true (not applicable here as `normally_remote` is false).
- **Equipment handover (d)** is conditionally required based on `company_equipment` (not applicable here as `company_equipment` is false).
- **Appointment (a)** and **Onboarding contact (b)** may be universal requirements but lack direct fact dependencies (unconfirmed in this case).
- **Referral award (x)** and **Anniversary benefit (y)** are not justified by the provided facts (e.g., no `cross_city_move` or other triggers).

## Execution Checklist
1. Parse the five facts from the work_order:  
   - `support_requested` = true  
   - `normally_remote` = false  
   - `company_equipment` = false  
   - `cohort_training` = false  
   - `cross_city_move` = false  

2. Check each catalog entry against the facts:  
   - **Section e (Relocation support):** Required when `support_requested` is true ✅  
   - **Section a (Appointment):** No direct fact dependency (unconfirmed) ❓  
   - **Section f (Remote access):** Not required (`normally_remote` is false) ❌  
   - **Section d (Equipment handover):** Not required (`company_equipment` is false) ❌  
   - **Section c (Training schedule):** Not required (`cohort_training` is false) ❌  
   - **Section b (Onboarding contact):** No direct fact dependency (unconfirmed) ❓  
   - **Sections x/y:** No fact justification ❌  

3. Add required sections one at a time:  
   - Add `e` (Relocation support) first (reward=1) ✅  
   - Skip other sections due to lack of fact-based justification ❌  

4. Submit when all required sections are selected:  
   - Draft = [`e`]  
   - Submit() when the draft contains exactly the required IDs (no duplicates, no missing) ✅  

## Cautions
- Do not assume sections are required based on name matches (e.g., "Relocation support" ≠ `support_requested` directly).
- Avoid including sections like `a`, `b`, `x`, or `y` without explicit fact-based justification.
- Ensure the draft contains exactly the required IDs in any order, with no duplicates.

Current observations and environment feedback always override this skill.