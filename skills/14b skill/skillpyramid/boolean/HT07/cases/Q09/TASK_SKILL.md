# Hotel Selection for Business Trips

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, using conditional logic involving arrival time, meeting schedules, and trip duration.

## Possible Strategies
Evaluate three ordered conditions (a, d, e) in sequence, selecting the first true condition's mapped hotel. If all conditions are false, use the default Qinglan Hotel.

## Retrieved Lessons
- HT-ht07-h05: Condition **a** (early meeting) maps to **Songting Hotel**.
- HT-ht07-h08: Default fallback to **Qinglan Hotel** when conditions **a**, **b**, and **c** are false.
- HT-ht07-h05: Condition **d** (arrival after 22:00) maps to **Yunbo Hotel**.
- HT-ht07-h05: Condition **e** (first visit) maps to **Hechuan Hotel**.

## Execution Checklist
1. **Parse trip details** to extract facts:
   - a: Meeting starts strictly before 09:00 on the morning after check-in (false in this case: 09:10).
   - d: Arrival at or after 22:00 on check-in date (true: 23:10).
   - e: First visit to the destination (true).
2. **Evaluate conditions in order**:
   - If **a** is true → Select **Songting Hotel**.
   - If **a** is false and **d** is true → Select **Yunbo Hotel**.
   - If **a** and **d** are false and **e** is true → Select **Hechuan Hotel**.
   - If all conditions are false → Use **Qinglan Hotel** as the default.
3. **Apply the first true condition**:
   - In this case, **a** is false, **d** is true → Select **Yunbo Hotel**.

## Cautions
- Ensure arrival time comparisons use local time as specified.
- Default hotel selection depends on condition ordering and truth evaluation.
- Do not override conditions if higher-priority conditions (e.g., **a**) are true.
- Verify that each of the six facts (a-f) is used exactly once across the three conditions.

Current observations and environment feedback always override this skill.