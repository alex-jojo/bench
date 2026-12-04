# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel for a business trip by evaluating ordered conditions (a-f) and mapping the first true condition to a hotel option.

## Possible Strategies
1. Evaluate conditions **a**, **d**, and **e** in sequence based on the task's ordered structure.
2. Use retrieved mappings: **a → Qinglan Hotel** (from HT-ht02-h05), **b AND c → Hechuan Hotel** (from HT-ht02-h14), and **b → Hechuan Hotel** (from HT-ht02-h10).
3. Apply default fallback if all conditions are false.

## Retrieved Lessons
- **hotel-selection-condition-evaluation**: Conditions are evaluated in strict order (a → d → e), with the first true condition dictating the hotel choice.
- **HT-ht02-h05**: If **a** (early meeting) is true, select **Qinglan Hotel**.
- **HT-ht02-h14**: If **b** (train) AND **c** (3+ nights) are true, select **Hechuan Hotel**.
- **HT-ht02-h12**: If **a**, **d**, and **e** are true, **Songting Hotel** is invalid (ruling it out for this scenario).

## Execution Checklist
1. Parse trip details:
   - **a**: Meeting starts before 09:00 on day after check-in (true: 08:30).
   - **d**: Arrival ≥22:00 on check-in date (false: 19:30).
   - **e**: First visit to the city (true).
   - **b**: Final leg is a train (true: high-speed train).
   - **c**: ≥3 consecutive nights (true: 3 nights).
   - **f**: ≥2 people (false: solo travel).
2. Evaluate conditions in order:
   - **a** is true → Select **Qinglan Hotel** (HT-ht02-h05).
   - If **a** were false, check **d** (false) → then **e** (true), but **e** is not mapped to a hotel in retrieved lessons.
3. Final selection: **Qinglan Hotel** (from **a** being true).

## Cautions
- **a** takes precedence over other conditions (even if **b** and **c** are true).
- **e** (first visit) is true but not mapped to a hotel in current evidence.
- If **a** is false, **d** and **e** may influence the choice, but their mappings are unclear.
- Default hotel is only used if all conditions are false (not applicable here).

Current observations and environment feedback always override this skill.