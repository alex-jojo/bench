# Business Travel Policy Hotel Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip itineraries to select the correct contract hotel based on company policy, prioritizing conditions a (early meeting), c (three-night stay), and d (late arrival) in that order.

## Possible Strategies
1. Check if condition a is true (meeting starts before 09:00 on the morning after check-in)
2. If a is false, check if condition c is true (booking covers 3+ consecutive nights)
3. If c is false, check if condition d is true (arrival at or after 22:00 on check-in date)
4. If all are false, use the default hotel

## Retrieved Lessons
- HT-ht12-h12: When condition a is true, Songting Hotel is selected
- HT-ht12-h18: Conditions a, c, and d are evaluated in sequence
- HT-ht12-h15: Train arrivals (condition b) and multi-night stays (condition c) can influence hotel selection

## Execution Checklist
1. [Check condition a] Verify if the first meeting starts strictly before 09:00 on the morning after check-in (true for 08:59, false for 09:00+)
2. [Check condition c] Confirm if the booking covers at least three consecutive nights
3. [Check condition d] Validate if hotel arrival is at or after 22:00 on the check-in date
4. [Select hotel] 
   - If a is true → Songting Hotel
   - If c is true → Qinglan Hotel (based on HT-ht12-h18)
   - If d is true → Hechuan Hotel (not explicitly mapped in retrieved skills, but inferred from default logic)
   - If all false → Qinglan Hotel (default per task description)

## Cautions
- Always evaluate conditions in the exact order a → c → d
- Inter-city arrival method (coach vs train) affects condition b, but it's not part of the current evaluation sequence
- Only the lead guest traveling makes condition f false, which doesn't directly impact this evaluation sequence
- Do not assume hotel mappings for conditions not explicitly covered by retrieved skills

Current observations and environment feedback always override this skill.