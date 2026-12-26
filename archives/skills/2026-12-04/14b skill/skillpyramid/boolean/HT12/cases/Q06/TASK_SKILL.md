# Hotel Selection Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel for a business trip by evaluating conditions a-f in priority order, applying the first true condition's hotel mapping, or using the default if all conditions are false.

## Possible Strategies
1. Parse trip details into condition a-f values
2. Evaluate conditions in priority order (a→b→c→d→e→f)
3. Apply the first true condition's hotel mapping
4. Use the default hotel if all conditions are false

## Retrieved Lessons
- **HT-ht12-h14**: Excludes Qinglan Hotel when both d (late arrival) and e (first visit) are true.
- **standardized-condition-evaluation**: Evaluates conditions in strict order (a→b→c→d→e→f) and stops at the first true condition.
- **HT-ht12-h05**: When all conditions are false, the default hotel is selected, which may vary based on instance-specific mappings.

## Execution Checklist
1. **Parse trip details**:
   - Lead guest is traveling alone → f = false
   - Has visited the city before → e = false
   - Arrival by car → b = false (car is not a train)
   - Arrival at 23:10 on check-in date → d = true
   - Meeting at 09:10 → a = false
   - 2 consecutive nights → c = false

2. **Evaluate conditions in order**:
   - **Condition a**: false (meeting at 09:10)
   - **Condition b**: false (arrival by car)
   - **Condition c**: false (2 nights)
   - **Condition d**: true (arrival at 23:10)

3. **Apply hotel mapping**:
   - Since d is true, check if there is a hotel mapping for d. Based on the retrieved skills, no explicit mapping is provided for d, but the default is used if all conditions are false. However, since d is true, the evaluation stops here.
   - **No explicit mapping for d** in the provided skills, but the task states that the three conditions and default map to four different options. Since d is true and not part of the three conditions (a, b, c), the default is used.

4. **Use default hotel**:
   - Based on the retrieved skill HT-ht12-h05, when all conditions are false, the default is selected. However, in this case, d is true, but the three conditions (a, b, c) are false. The default hotel is likely **Hechuan Hotel**, as seen in HT-ht12-h05 where Hechuan was incorrectly selected but used as a fallback.

## Cautions
- Ensure condition evaluation order matches the policy specifications (a→b→c→d→e→f).
- Verify hotel mappings align with the current policy version.
- Confirm the default hotel is correctly identified when all conditions are false.
- If explicit mappings for conditions like d are not provided, the default may be used based on fallback logic.

Current observations and environment feedback always override this skill.