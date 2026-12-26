# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel for a business trip based on the company's travel policy, which evaluates arrival time, transport mode, meeting schedules, and other conditions.

## Possible Strategies
Evaluate conditions in order: 
1. Check if condition a (early meeting) applies using the shared evaluation skill.
2. If false, check if condition b (train arrival) and d (late arrival) apply.
3. If false, check if condition c (three nights) and d apply.
4. Use default Hechuan Hotel if all conditions fail.

## Retrieved Lessons
- HT-ht08-h16: Qinglan Hotel is selected when condition a (early meeting) and b (train arrival) are both true.
- HT-ht08-h10: Hechuan Hotel is selected when condition c (three nights) and d (late arrival) are true, after condition a is false.
- HT-ht08-h01: Yunbo Hotel is selected when condition b (train arrival) and d (late arrival) are true, after condition a is false.

## Execution Checklist
1. Evaluate condition a using the shared `evaluate-condition-a-check` skill.
   - If true, apply hotel selection logic for condition a (not explicitly defined here).
2. If condition a is false, check:
   - Lead guest's final intercity leg is a train (condition b = true).
   - Arrival time is at or after 22:00 on check-in date (condition d = true).
   - If both b and d are true, select **Yunbo Hotel**.
3. If condition b and d are false, check:
   - Booking covers at least three consecutive nights (condition c = true).
   - If c and d are true, select **Hechuan Hotel**.
4. If all conditions fail, select **Hechuan Hotel** as the default.

## Cautions
- Strictly follow the condition evaluation order: a → b+d → c+d → default.
- Arrival time cutoff for condition d is 22:00 on the check-in date (local time).
- Only train arrivals (not flights, buses, or cars) trigger condition b.
- The default hotel is Hechuan Hotel if no conditions are met.

Current observations and environment feedback always override this skill.