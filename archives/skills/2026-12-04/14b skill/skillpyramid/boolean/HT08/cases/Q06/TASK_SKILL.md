# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel for a business trip based on six predefined conditions (a-f) and a default option when all conditions fail.

## Possible Strategies
Evaluate conditions in priority order: 
1. Check if lead guest arrives by train after 22:00 (conditions b AND d)
2. Check if first meeting starts before 09:00 (condition a)
3. Check if group size ≥2 AND 3+ nights (conditions f AND c)
Use default if all conditions fail.

## Retrieved Lessons
- HT-ht08-h01: Train arrival after 22:00 selects Yunbo Hotel
- HT-ht08-h15: Early meeting (a) selects Songting Hotel
- HT-ht08-h19: Early meeting (a) selects Hechuan Hotel
- check-meeting-early: Delegates to condition a evaluation

## Execution Checklist
1. [Check train arrival after 22:00]
   - Use atomic-condition-check for conditions b (train) and d (arrival ≥22:00)
   - If both true → Select **Yunbo Hotel**

2. [Check early meeting]
   - Use atomic-condition-check for condition a (meeting <09:00)
   - If true → Select **Songting Hotel** (per HT-ht08-h15)

3. [Check group size and nights]
   - Use atomic-condition-check for conditions f (group ≥2) and c (3+ nights)
   - If both true → Select **Hechuan Hotel**

4. [Default selection]
   - If all above fail → Select **Qinglan Hotel**

## Cautions
- Arrival time interpretation must account for midnight cutoffs (22:00 on check-in date)
- Condition b only applies to trains (not buses, flights, or cars)
- Default selection (Qinglan Hotel) applies when all conditions fail
- Do not assume condition order beyond the three prioritized checks

Current observations and environment feedback always override this skill.