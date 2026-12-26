# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for a business trip itinerary based on condition-to-hotel mappings using structured evaluation logic.

## Possible Strategies
Evaluate conditions in the strict order a → d → b. Map the first true condition to its corresponding hotel using retrieved skill patterns.

## Retrieved Lessons
- **condition-d-to-yunbo-hotel-mapping**: If arrival is at or after 22:00 on the check-in date (d = true), select Yunbo Hotel.
- **HT-ht10-h08**: If the first meeting starts strictly before 09:00 on the morning after check-in (a = true), select Qinglan Hotel.
- **HT-ht10-h12**: If the lead guest arrives via train (b = true), select Yunbo Hotel.

## Execution Checklist
1. **Evaluate condition a**: Check if the first meeting starts strictly before 09:00 on the morning after check-in.
   - In this case, the meeting starts at 08:30 → **a = true**.
   - Map to **Qinglan Hotel** per HT-ht10-h08.

2. **If a is false, evaluate condition d**: Check if arrival is at or after 22:00 on the check-in date.
   - Arrival is at 23:00 → **d = true**.
   - Map to **Yunbo Hotel** per condition-d-to-yunbo-hotel-mapping.

3. **If d is false, evaluate condition b**: Check if the lead guest's final intercity leg is via train.
   - Arrival via high-speed train → **b = true**.
   - Map to **Yunbo Hotel** per HT-ht10-h12.

4. **Default hotel**: If all conditions are false, select the default (not applicable here as a is true).

## Cautions
- Always evaluate conditions in the strict order: **a → d → b**.
- Ensure no prior conditions override the evaluation sequence.
- Default hotel must be explicitly defined if all conditions are false.

Current observations and environment feedback always override this skill.