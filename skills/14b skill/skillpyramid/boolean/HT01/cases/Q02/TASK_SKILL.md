# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options (Songting, Yunbo, Hechuan, Qinglan) based on three ordered conditions derived from trip facts (a-f), using the first true condition or a default if all are false.

## Possible Strategies
Evaluate conditions in sequence, prioritizing:
1. Conditions involving early meetings (a) and first visits (e) or intercity train arrivals (b).
2. Conditions involving three-night stays (c) and late arrivals (d).
3. Conditions involving group size (f) or other residual factors.

## Retrieved Lessons
- **hotel-selection-protocol**: Conditions must be evaluated in strict order (a → f). The first true condition determines the hotel.
- **HT-ht01-h05**: If a (meeting before 09:00) and f (≥2 travelers) are true, Qinglan Hotel is selected.
- **HT-ht01-h10**: When b (train arrival) and d (arrival after 22:00) are true, Hechuan Hotel is selected (but this was incorrect in H03, suggesting possible mapping ambiguity).
- **HT-ht01-h03**: If b (train) and c (3 nights) are true, Hechuan Hotel was incorrectly selected, implying the default might be Songting.

## Execution Checklist
1. **Parse trip facts**:
   - a = Meeting starts before 09:00 on the day after check-in (True: 08:59).
   - b = Final leg is a train (False: intercity coach).
   - c = ≥3 consecutive nights (True: 3 nights).
   - d = Arrival ≥22:00 on check-in date (True: 22:00).
   - e = First visit to city (True).
   - f = ≥2 travelers (True: 2 people).

2. **Evaluate conditions in order**:
   - **Condition 1**: Likely a AND f (early meeting + ≥2 travelers) → True.
   - **Condition 2**: Likely c AND d (3 nights + late arrival) → True.
   - **Condition 3**: Likely e OR b (first visit OR train) → e is true, b is false → True.

3. **Select the first true condition's hotel**:
   - If Condition 1 (a AND f) is true → **Qinglan Hotel** (per HT-ht01-h05).
   - If Condition 1 is false, evaluate Condition 2 (c AND d) → **Hechuan Hotel** (per HT-ht01-h10).
   - If Condition 2 is false, evaluate Condition 3 (e OR b) → **Songting Hotel** (default from HT-ht01-h03).

4. **Final Decision**:
   - Since **a AND f** is true, select **Qinglan Hotel**.

## Cautions
- Conditions must be evaluated in strict order; do not skip or reorder.
- Hotel-to-condition mappings are inferred from historical submissions (e.g., HT-ht01-h05 links a AND f to Qinglan).
- If all conditions are false, use the default (likely Songting Hotel, as in HT-ht01-h03).
- Avoid assuming mappings not explicitly supported by feedback (e.g., HT-ht01-h10's Hechuan Hotel may not apply here due to b being false).

Current observations and environment feedback always override this skill.