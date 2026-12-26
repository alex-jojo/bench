# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel for a business trip by evaluating conditions a-f in priority order, using predefined condition-to-hotel mappings.

## Possible Strategies
Evaluate conditions in the strict order a→b→c→d→e→f. If any condition is true, select the mapped hotel. If all are false, use the default hotel.

## Retrieved Lessons
- HT-ht12-h14: Exclude Qinglan Hotel when both d (arrival ≥22:00) and e (first visit) are true.
- HT-ht12-h11: Select Qinglan Hotel when condition a (early meeting) is true.
- standardized-condition-evaluation: Follow strict priority order a→b→c→d→e→f for condition evaluation.

## Execution Checklist
1. **Check condition a**: If the first meeting starts strictly before 09:00 (true in this case), select Qinglan Hotel (from HT-ht12-h11).
2. **If a is false**, check condition b: If the lead guest arrived by train (false here, intercity coach), skip.
3. **If b is false**, check condition c: If booking covers ≥3 nights (true here), select mapped hotel.
4. **If c is false**, check condition d: If arrival is ≥22:00 (true here) and e (first visit, true), exclude Qinglan Hotel (from HT-ht12-h14).
5. **If d is false**, check condition e: If first visit (true here), select mapped hotel.
6. **If e is false**, check condition f: If ≥2 people (true here), select mapped hotel.
7. **If all are false**, use the default hotel.

## Cautions
- Always evaluate conditions in the strict order a→b→c→d→e→f.
- Exclude Qinglan Hotel when both d and e are true, even if another condition is true.
- Ensure accurate interpretation of "intercity coach" (b = false) and "first visit" (e = true).

Current observations and environment feedback always override this skill.