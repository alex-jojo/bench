# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a-f in sequence, applying policy rules from retrieved skills to determine hotel selection based on trip characteristics.

## Possible Strategies
1. Evaluate conditions a (early meeting), b (train arrival), and c (three consecutive nights) in order.
2. Apply policy overrides for d (arrival time), e (first visit), and f (multiple travelers) when applicable.
3. Use retrieved skill patterns to map conditions to hotels while respecting priority rules.

## Retrieved Lessons
- **Condition c (three consecutive nights)** maps to **Qinglan Hotel** when it is the first true condition (ht-ht10-h07).
- **Condition d (arrival after 22:00)** and **e (first visit)** overrides are only applied when both are true (HT-ht10-h13).
- **Hechuan Hotel** is excluded when **d** is true (HT-ht10-h15).
- **Qinglan Hotel** is ruled out for **condition a** scenarios (HT-ht10-h16).

## Execution Checklist
1. **Identify conditions**: 
   - a = false (meeting at 09:30)
   - b = false (flight arrival)
   - c = true (3 consecutive nights)
   - d = false (arrival at 19:30)
   - e = true (first visit)
   - f = false (only lead guest)
2. **Evaluate priority order**: 
   - Check if **c** is the first true condition (yes, a and b are false).
3. **Apply mapping**: 
   - Select **Qinglan Hotel** for condition c (ht-ht10-h07).
4. **Verify overrides**: 
   - No d/e override needed (d is false).
   - No conflicting rules for c.

## Cautions
- Assumes strict condition evaluation order (a → b → c).
- Overrides depend on specific condition truth values (e.g., d/e for HT-ht10-h13).
- Avoid selecting Hechuan Hotel when b is true (HT-ht10-h15).
- Ensure condition c is the first true condition before applying its mapping.

Current observations and environment feedback always override this skill.