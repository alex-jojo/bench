# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional-multi-select task to identify required onboarding sections based on employee profile flags and company policy.

## Possible Strategies
Evaluate each catalog entry against the five defined facts using company policy rules, adding only sections explicitly required by the evidence. Prioritize sections directly tied to factual conditions, and avoid assumptions based on section names alone.

## Retrieved Lessons
- **multi-select-ol09-r15** (keyword_score=1.000): Confirms that **Appointment (a)** is required when the initial request explicitly mentions preparing a welcome letter. Other sections like **d**, **e**, **c**, or **f** are only required if their corresponding flags are true.
- **multi-select-ol09-r12** (keyword_score=0.636): Emphasizes fact-based evaluation, noting that sections like **e** and **x** should be excluded unless explicitly triggered by policy.

## Execution Checklist
1. **Parse employee profile flags** from the work_order (e.g., `cohort_training`, `company_equipment`, etc.).
2. **Cross-reference each catalog entry** with the flags:
   - **Appointment (a)** is required if the initial request explicitly mentions preparing a letter (as in this case).
   - **Training schedule (c)** is required only if `cohort_training` is true.
   - **Equipment handover (d)** is required only if `company_equipment` is true.
   - **Relocation support (e)** is required only if `support_requested` is true.
   - **Remote access (f)** is required only if `normally_remote` is true.
   - **Referral award (x)** and **Anniversary benefit (y)** are unrelated to the provided facts and should be excluded unless explicitly triggered by policy.
3. **Apply company policy** to determine required sections. Do not assume sections are required based on name matching alone.
4. **Submit** the final selection when the draft contains each required ID exactly once.

## Cautions
- Do not add sections like **x** or **y** unless explicitly required by policy, as they are unrelated to the provided facts.
- All flags being false may indicate no sections are required, but verify against policy and the initial request.
- If the initial request explicitly mentions preparing a letter (as here), **Appointment (a)** is required regardless of flag status.

Current observations and environment feedback always override this skill.