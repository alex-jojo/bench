# Hotel Selection Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel from four options based on the company's travel policy, which evaluates conditions in a strict priority order (a > d > e > c > b > f).

## Possible Strategies
1. Evaluate conditions in priority order: a (early meeting), d (late arrival), e (first visit), c (consecutive nights), b (train travel), f (group size).
2. Apply specific hotel selection rules based on the first true condition and supporting facts.
3. Use default selection if no conditions apply.

## Retrieved Lessons
- **HT-ht01-h09**: Select Qinglan Hotel when three consecutive nights (c) and train travel (b) are both true, with c being the first true condition.
- **HT-ht01-h18**: Select Qinglan Hotel when first visit (e) and train travel (b) are both true, with e being the first true condition.
- **HT-ht01-h13**: Select Qinglan Hotel when late arrival (d) is the first true condition.
- **HT-ht01-h10**: Select Hechuan Hotel when late arrival (d) is the first true condition.
- **evaluate-conditions-for-hotel-selection**: Strictly evaluate conditions in the order a > d > e > c > b > f to identify the first true condition.

## Execution Checklist
1. **Check Condition a**: Is the first meeting before 09:00 on the morning after check-in?  
   - *True*: If yes, hotel selection defaults to the default policy (not explicitly defined in retrieved skills).
   - *False*: Proceed to evaluate next condition.

2. **Check Condition d**: Is arrival at or after 22:00 on the check-in date?  
   - *True*: Use HT-ht01-h13 or HT-ht01-h10 to select Qinglan or Hechuan Hotel.
   - *False*: Proceed to evaluate next condition.

3. **Check Condition e**: Is this the lead guest's first visit?  
   - *True*: Verify if train travel (b) is also true. If yes, select Qinglan Hotel (HT-ht01-h18).
   - *False*: Proceed to evaluate next condition.

4. **Check Condition c**: Is the booking for at least three consecutive nights?  
   - *True*: Verify if train travel (b) is also true. If yes, select Qinglan Hotel (HT-ht01-h09).
   - *False*: Proceed to evaluate next condition.

5. **Check Condition b**: Is the lead guest's final intercity leg a train?  
   - *True*: If group size (f) is also true, select Yunbo Hotel (HT-ht01-h16).
   - *False*: Proceed to evaluate next condition.

6. **Check Condition f**: Are at least two people on the trip?  
   - *True*: Default to unspecified hotel selection logic.
   - *False*: Default to unspecified hotel selection logic.

## Cautions
- Ensure conditions are evaluated strictly in the specified priority order (a > d > e > c > b > f).
- The default hotel selection is not explicitly defined in retrieved skills and may require additional policy clarification.
- Do not assume hotel mappings for conditions not explicitly covered by retrieved rules (e.g., condition a).
- If a condition's supporting fact (e.g., b for HT-ht01-h09) is not explicitly true, do not apply the rule.

Current observations and environment feedback always override this skill.