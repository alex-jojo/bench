# Hotel Policy Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate company travel policy conditions (a-f) to select the correct contract hotel from four options, prioritizing the first true condition in a predefined order.

## Possible Strategies
1. Parse trip details to identify truth values for conditions a-f
2. Evaluate conditions in order of priority (a > b > c > d > e > f)
3. Select hotel mapped to first true condition or default if all are false

## Retrieved Lessons
- From hotel-selection-condition-evaluation: Conditions must be evaluated sequentially with strict priority order
- From HT-ht02-h05: When condition a (early meeting) is true, Qinglan Hotel is the required selection
- From HT-ht02-h12: Arrival time comparisons must consider local time and date boundaries

## Execution Checklist
1. Verify meeting time: If starts strictly before 09:00 on day after check-in (condition a), select Qinglan Hotel
2. If a is false, check if final intercity leg is by train (condition b) and arrival ≥22:00 (condition d)
3. If both b and d are true, select hotel mapped to this combination
4. If all conditions a-f are false, apply default selection rule

## Cautions
- Must strictly follow condition evaluation order (a > b > c > d > e > f)
- Arrival time comparisons require local time zone awareness (22:00 on check-in date vs 00:20 next day)
- Default hotel selection only occurs when all conditions are false
- Condition mappings to hotels are not explicitly defined in task rules

Current observations and environment feedback always override this skill.