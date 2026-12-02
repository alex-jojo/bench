# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions a→b→c in priority order.

## Possible Strategies
1. Check if condition a (meeting before 09:00 on check-in day after) is true
2. If a is false, check condition b (train intercity leg)
3. If b is false, check condition c (3 consecutive nights)
4. If all conditions are false, use default selection

## Retrieved Lessons
- When condition a is true (meeting at 08:59), select Songting Hotel (HT-ht12-h20)
- Train intercity leg (condition b) selects Songting Hotel if a is false (HT-ht12-h15)
- 3-night stay (condition c) selects Songting Hotel if a/b are false (HT-ht12-h19)
- First visit (condition e) with extended stay and late arrival selects non-Qinglan options (HT-ht12-h14)

## Execution Checklist
- Confirm lead guest's travel status: only traveler (f=false)
- Verify arrival method: conventional passenger train (b=true)
- Check stay duration: 3 consecutive nights (c=true)
- Confirm arrival time: 21:59 (d=false)
- Verify meeting time: 08:59 (a=true)
- Evaluate conditions in priority order: a → b → c

## Cautions
- Strictly follow a→b→c priority order
- Ensure condition a takes precedence even if other conditions are true
- Verify arrival time cutoff (22:00) for condition d
- Confirm lead guest's visit history for condition e
- Exclude Qinglan Hotel only when specific conditions (e, c, d) are met

Current observations and environment feedback always override this skill.