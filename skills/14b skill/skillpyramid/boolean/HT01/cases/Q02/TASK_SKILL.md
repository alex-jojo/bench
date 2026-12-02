# Hotel Selection Based on Business Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four available options based on the company's travel policy conditions and their priority order.

## Possible Strategies
Evaluate conditions in priority order (a > d > e > c > b > f) to identify the first true condition, then map to the corresponding hotel using predefined rules. If no conditions apply, use the default hotel selection.

## Retrieved Lessons
- **HT-ht01-h09**: Condition c (3 consecutive nights) and b (train travel) map to Qinglan Hotel.
- **HT-ht01-h13**: Condition d (arrival ≥22:00) maps to Qinglan Hotel.
- **HT-ht01-h10**: Condition d (arrival ≥22:00) maps to Hechuan Hotel.
- **HT-ht01-h20**: Conditions d (arrival ≥22:00) and e (first visit) map to Hechuan Hotel.
- **evaluate-conditions-for-hotel-selection**: Conditions are evaluated in the strict order a > d > e > c > b > f.

## Execution Checklist
1. **Check Condition a**: Determine if the meeting starts strictly before 09:00 on the morning after check-in. If true, proceed to default hotel selection (not explicitly defined in this task).
2. **Check Condition d**: If a is false, verify if arrival is at or after 22:00 on the check-in date. If true, select Qinglan Hotel (HT-ht01-h13) or Hechuan Hotel (HT-ht01-h10/HT-ht01-h20) based on additional conditions.
3. **Check Condition e**: If d is false, verify if this is the lead guest's first visit. If true, select Hechuan Hotel (HT-ht01-h20) if d is also true.
4. **Check Condition c**: If e is false, verify if the booking covers at least three consecutive nights. If true, select Qinglan Hotel (HT-ht01-h09) if condition b (train travel) is also true.
5. **Check Condition b**: If c is false, verify if the lead guest's final intercity leg is a train. If true, select Yunbo Hotel (HT-ht01-h16) if condition f (≥2 travelers) is also true.
6. **Check Condition f**: If all prior conditions are false, verify if at least two people are on the trip. If true, default to unspecified hotel (not covered by lessons).

## Cautions
- **Conflicting Mappings**: Conditions like d (arrival ≥22:00) map to different hotels (Qinglan vs. Hechuan) in different lessons. Ensure priority order resolves this.
- **Default Hotel Ambiguity**: The default hotel is not explicitly defined in the task context. If all conditions are false, the agent must choose from the four available options based on policy.
- **Intercity Coach (b = false)**: Eliminates train-related conditions (b and HT-ht01-h09/HT-ht01-h16).

Current observations and environment feedback always override this skill.