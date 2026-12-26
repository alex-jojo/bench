# Hotel Selection for Business Trip Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating conditions a-f in sequence and selecting the first applicable rule.

## Possible Strategies
Evaluate conditions in the order a → b → c → d → e → f. The first true condition determines the hotel selection. If no conditions are true, apply the default hotel.

## Retrieved Lessons
- HT-ht03-h09: If condition **a** (early meeting) is the first true condition, select **Songting Hotel**.
- HT-ht03-h12: If **c** (three consecutive nights) and **d** (arrival ≥22:00) are both true, select **Hechuan Hotel**.
- HT-ht03-h20: If **b** (train travel) is the first true condition and **c** and **d** are also true, select **Yunbo Hotel**.

## Execution Checklist
1. **Parse trip details** to identify values for conditions a-f:
   - **a**: Meeting starts before 09:00 on the morning after check-in (true if 08:59).
   - **b**: Lead guest arrives by train (true for conventional passenger train).
   - **c**: Booking covers 3 consecutive nights (true in this case).
   - **d**: Arrival at or after 22:00 on check-in date (false for 21:59).
   - **e**: First visit to the city (false in this case).
   - **f**: At least two people on the trip (false since only the lead guest is traveling).

2. **Evaluate conditions in order**:
   - **a** is true (meeting starts at 08:59), so the evaluation stops here. No further conditions are checked.

3. **Map the first true condition** to the corresponding hotel:
   - Since **a** is true and evaluated first, select **Songting Hotel** as per HT-ht03-h09.

4. **Apply the default** if all conditions are false (not applicable here).

## Cautions
- Strictly follow the evaluation order: a → b → c → d → e → f.
- Arrival time comparisons (e.g., 22:00 cutoff) must be precise.
- First visit status (e) and group size (f) must be explicitly checked even if not mentioned in the trip details.
- Do not assume hotel mappings for conditions not explicitly covered by retrieved skills.

Current observations and environment feedback always override this skill.