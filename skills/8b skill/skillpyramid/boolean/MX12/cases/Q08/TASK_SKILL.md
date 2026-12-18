# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating service failure, customer impact, deadlines, and sender role against organizational policy conditions.

## Possible Strategies
1. Check if service failure with customer impact or no workaround exists (P0)
2. If not, check for deadline or urgent request (P1)
3. If not, check if sender is executive (P2)
4. Default to P3 if no conditions apply

## Retrieved Lessons
- **Condition 1**: (Service failure AND customer impact) OR no workaround → P0
- **Condition 2**: Deadline OR urgent request → P1
- **Condition 3**: Executive sender → P2
- **Default**: P3 if all conditions fail

## Execution Checklist
1. **Check Condition 1**: 
   - Is service failure reported (a)? No
   - Is customer's business affected (b)? Yes
   - Is no workaround available (c)? No
   - **Result**: (False AND True) OR False = False → Condition 1 fails

2. **Check Condition 2**: 
   - Is deadline stated (d)? No
   - Is urgent request explicitly stated (f)? No
   - **Result**: False OR False = False → Condition 2 fails

3. **Check Condition 3**: 
   - Is sender an executive (e)? No
   - **Result**: False → Condition 3 fails

4. **Default**: All conditions failed → Assign **P3**

## Cautions
- Assumes email content accurately reflects service status and customer impact
- May misclassify if deadline urgency is ambiguous
- Prioritizes condition checks in strict order (P0 > P1 > P2 > P3)
- Does not account for workaround availability in P1/P2 evaluations
- Requires clear email content for accurate condition evaluation

Current observations and environment feedback always override this skill.