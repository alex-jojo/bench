# Hotel Selection Condition Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel based on the company's travel policy by evaluating conditions a-f in sequence, with fallback to default hotel if all conditions are false.

## Possible Strategies
Evaluate conditions in the order a → b → c → d → e → f. Select the hotel mapped to the first true condition. If no conditions are true, apply the default hotel selection.

## Retrieved Lessons
- HT-ht03-h20: When **b** (train arrival) is the first true condition, and **c** (three consecutive nights) and **d** (arrival after 22:00) are also true, select **Yunbo Hotel**.
- HT-ht03-h12: When **c** (three consecutive nights) and **d** (arrival after 22:00) are true, select **Hechuan Hotel**.
- HT-ht03-h08: When **e** (first visit) and **b** (train arrival) are both true, select **Songting Hotel**.

## Execution Checklist
1. Parse the trip details to identify the lead guest's arrival time, mode of travel, number of nights, and whether this is their first visit.
2. Evaluate conditions in the following order:
   - **a**: Is the first meeting before 09:00 on the morning after check-in?
   - **b**: Is the final intercity leg a train?
   - **c**: Are there at least three consecutive nights?
   - **d**: Is the arrival time at or after 22:00 on the check-in date?
   - **e**: Is this the lead guest's first visit?
   - **f**: Are at least two people on the trip?
3. Select the hotel corresponding to the first true condition:
   - If **a** is true → **Songting Hotel**
   - If **b** is true (and **c** and **d** are also true) → **Yunbo Hotel**
   - If **c** and **d** are true → **Hechuan Hotel**
   - If **e** and **b** are true → **Songting Hotel**
   - If no conditions are true → **Qinglan Hotel** (default)

## Cautions
- Strictly follow the evaluation order (a → b → c → d → e → f). Earlier conditions override later ones.
- Verify arrival time cutoffs (22:00) are applied correctly, using local destination time.
- Confirm that intercity train status is correctly identified for condition **b**.
- If conditions are ambiguous or incomplete, apply the default hotel selection.

Current observations and environment feedback always override this skill.