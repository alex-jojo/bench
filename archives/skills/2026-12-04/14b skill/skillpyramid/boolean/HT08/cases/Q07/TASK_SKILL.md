# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate company travel policy conditions (a-f) to select the correct contract hotel from four options.

## Possible Strategies
1. Check if condition a (early meeting) is true first
2. If false, check if condition (b AND d) is true (train arrival after 22:00)
3. If false, check if condition (e AND f) is true (first visit with group ≥2)
4. If all false, use default Qinglan Hotel

## Retrieved Lessons
- HT-ht08-h01: Train arrival after 22:00 maps to Yunbo Hotel
- HT-ht08-h15/19: Early meeting (condition a) maps to Songting/Hechuan
- atomic-condition-check: Shared evaluation framework for conditions a-f

## Execution Checklist
1. [Check condition a] - Meeting starts before 09:00?
   - Input: check-in date and meeting time (14:00)
   - Result: False (meeting at 14:00)
2. [Check condition (b AND d)] - Train arrival after 22:00?
   - Input: travel mode (train) and arrival time (20:40)
   - Result: False (arrival at 20:40 < 22:00)
3. [Check condition (e AND f)] - First visit with group ≥2?
   - Input: first visit status (true) and group size (3)
   - Result: True
4. Select Hechuan Hotel as this is the first true condition

## Cautions
- Must follow strict condition evaluation order
- Arrival time comparisons require precise cutoffs (22:00)
- Default selection only occurs when all conditions are false
- Local transfers (metro) are ignored for condition b evaluation

Current observations and environment feedback always override this skill.