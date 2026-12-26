# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the appropriate contract hotel for a business trip based on the company's travel policy, using condition evaluation logic.

## Possible Strategies
Evaluate conditions in strict order (a → b → c → d → e → f), using the first true condition to select a hotel. Map conditions to hotels via predefined rules, with defaults for when all conditions are false.

## Retrieved Lessons
- **condition-d-to-yunbo-hotel-mapping**: If arrival is at or after 22:00 on check-in date (d = true), select Yunbo Hotel.
- **HT-ht10-h07**: If booking covers 3+ nights (c = true) **and** it's the lead guest's first visit (e = true), select Qinglan Hotel.
- **HT-ht10-h02**: If the first meeting starts before 09:00 (a = true), select Songting Hotel.

## Execution Checklist
1. **Parse trip details**:
   - Check if the first meeting starts strictly before 09:00 on the morning after check-in (a = true).
   - Verify if the lead guest arrives by train (b = true) or intercity coach (b = false).
   - Confirm if the booking spans 3+ consecutive nights (c = true).
   - Check if arrival is at or after 22:00 on check-in date (d = true).
   - Determine if it's the lead guest's first visit (e = true).
   - Confirm at least two travelers (f = true).

2. **Evaluate conditions in order**:
   - If **a = true**, select **Songting Hotel**.
   - If **b = true**, select **Yunbo Hotel**.
   - If **c = true and e = true**, select **Qinglan Hotel**.
   - If **d = true**, select **Yunbo Hotel**.
   - If **e = true and f = true**, consider default unless earlier conditions are true.
   - If **all conditions are false**, use **Hechuan Hotel** as the default.

3. **Finalize selection**:
   - Ensure the first true condition is applied.
   - Use the corresponding hotel from the mapping rules.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Time thresholds (e.g., 22:00 cutoff) must be interpreted precisely.
- Ensure that all six facts (a-f) are uniquely used across conditions in the evaluation framework.
- If multiple conditions are true, only the **first** in the ordered sequence applies.

Current observations and environment feedback always override this skill.