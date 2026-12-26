# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determines email priority (P0-P3) by evaluating service failure, customer impact, workaround availability, deadlines, executive sender, and urgent requests in sequence according to organizational policy.

## Possible Strategies
1. Check if the email contains a service failure (a) and customer impact (b) or no workaround (c) → P0
2. If not, check for deadline (d) with executive sender (e) or explicit urgent request (f) → P1
3. If not, check for executive sender (e) or explicit urgent request (f) → P2
4. If none apply, default to P3

## Retrieved Lessons
- mx-mx06-h15: Use standardized condition-evaluation logic for priority levels
- condition-evaluation-logic: Sequential condition checking for priority determination
- mx-mx06-h03: Condition evaluation logic for email prioritization

## Execution Checklist
1. **Check for P0 conditions**: 
   - Is there a service failure (a)? No
   - Is customer business affected (b)? No
   - Is no workaround available (c)? No
   - ❌ Condition not met

2. **Check for P1 conditions**: 
   - Is there a deadline (d)? No
   - Is sender an executive (e)? Yes
   - Is there an explicit urgent request (f)? Yes
   - (d AND e) OR f = (False AND True) OR True = True
   - ✅ Condition met → Assign P1

3. **Check for P2 conditions**: 
   - Not required since P1 condition was met

## Cautions
- Ensure conditions are evaluated in strict order (P0 > P1 > P2 > P3)
- Executive sender (e) and urgent request (f) alone can trigger P1 or P2 depending on condition order
- Verify deadlines (d) and workarounds (c) explicitly as their absence may influence priority

Current observations and environment feedback always override this skill.