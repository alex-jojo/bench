# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for business trips based on the company's travel policy, prioritizing conditions involving late-night arrivals (d), train travel (b), and multi-night stays (c).

## Possible Strategies
Evaluate conditions in strict order:
1. Check if arrival after 22:00 (d), train travel (b), and ≥3 nights (c) are all true
2. Verify if first visit (e) and meeting before 09:00 (a) are both true
3. Confirm if ≥2 travelers (f) is true
Select hotel based on first-matching condition or default

## Retrieved Lessons
- HT-ht06-h11: Select Yunbo Hotel for d AND b AND c (late-night train arrival with ≥3 nights)
- HT-ht06-h17: Qinglan Hotel for b AND f (train travel with ≥2 travelers)
- HT-ht06-h01: Default fallback to Qinglan Hotel when all conditions are false

## Execution Checklist
1. Confirm arrival time (23:10) ≥ 22:00 → d = true
2. Confirm final intercity leg is train → b = true
3. Confirm ≥3 consecutive nights (5 nights) → c = true
4. If all true, select **Yunbo Hotel** (HT-ht06-h11 condition)
5. If any of d, b, c is false, check next condition:
   - Confirm first visit (e = false) and meeting before 09:00 (a = true)
   - If both true, select hotel mapped to a (not Qinglan per HT-ht06-h01)
6. If all conditions false, fall back to **Qinglan Hotel**

## Cautions
- Strict evaluation order: d/b/c → a/e → f
- Late-night train arrivals (d AND b) with ≥3 nights (c) have priority
- Traveling alone (f = false) disqualifies HT-ht06-h17 condition
- Default fallback only applies when all six conditions are explicitly false

Current observations and environment feedback always override this skill.