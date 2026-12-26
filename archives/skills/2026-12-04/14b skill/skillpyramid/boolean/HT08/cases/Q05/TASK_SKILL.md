# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel for a business trip based on the company's travel policy, using conditions derived from arrival time, travel mode, meeting schedules, and group size.

## Possible Strategies
1. Evaluate condition (b AND d) first: arrival by train (b) and arrival at or after 22:00 (d).
2. If false, check condition (a): early meeting before 09:00.
3. If false, check condition (c AND f): three-night stay and group size ≥2.
4. If all conditions fail, use the default hotel.

## Retrieved Lessons
- **HT-ht08-h01**: Select **Yunbo Hotel** when the lead guest arrives by train **and** arrives at or after 22:00 on the check-in date.
- **HT-ht08-h15/HT-ht08-h19**: Select **Songting/Hechuan Hotel** if the first meeting after check-in starts before 09:00 (condition a).
- **atomic-condition-check**: Reusable logic for evaluating individual conditions (a-f) using specific inputs.

## Execution Checklist
1. **Check condition (b AND d)**:
   - Use the lead guest's final intercity leg (high-speed train → b = true).
   - Compare arrival time (00:20 on day after check-in) with 22:00 on check-in date (d = true).
   - If both true, select **Yunbo Hotel**.
2. **If (b AND d) is false**, check condition (a):
   - Evaluate if the first meeting starts before 09:00 (14:00 → a = false).
   - If true, select **Songting/Hechuan Hotel** (depending on other conditions).
3. **If (a) is false**, check condition (c AND f):
   - Booking covers one night (c = false).
   - Group size is 3 (f = true).
   - Since c is false, this condition fails.
4. **If all conditions fail**, use the default **Qinglan Hotel**.

## Cautions
- **Strict evaluation order**: Conditions must be evaluated in sequence (b AND d → a → c AND f).
- **Default hotel**: Only used when all conditions fail.
- **Local time interpretation**: Arrival times must be treated as local to the destination city.
- **Condition overlap**: Ensure each of the six facts (a-f) is used exactly once across the three conditions.

Current observations and environment feedback always override this skill.