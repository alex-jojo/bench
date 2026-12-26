# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a three-tiered condition evaluation framework.

## Possible Strategies
1. Check for service failure + business impact (P0)
2. Verify no workaround + deadline (P1)
3. Confirm executive sender or urgent request (P2)
4. Default to P3 if none apply

## Retrieved Lessons
- The priority-evaluation-framework establishes a strict evaluation order where P0 overrides P1/P2, and P1 overrides P2.
- MX-mx03-h05 confirms that no workaround (c) and deadline (d) together trigger P1.
- MX-mx03-h12 highlights that executive sender (e) with explicit urgency (f) could override lower conditions, but only if Conditions 1-2 are false.

## Execution Checklist
1. **Check Condition 1 (P0):** 
   - Does the email report a service failure (a) AND is the customer's business affected (b)?
   - In this case: a = false (service normal), b = true → Condition 1 false

2. **Check Condition 2 (P1):** 
   - Is there no workaround (c) AND is a deadline stated (d)?
   - In this case: c = true, d = true (Nov 10 09:00) → Condition 2 true → Assign **P1**

3. **Check Condition 3 (P2):** 
   - Only if Conditions 1-2 are false: Is sender an executive (e) OR explicit urgency request (f)?
   - In this case: e = true (COO), f = false (usual schedule) → Not evaluated due to Condition 2 being true

4. **Default (P3):** 
   - Only if all conditions are false

## Cautions
- Strictly follow evaluation order: P0 → P1 → P2
- A deadline (d) alone does not trigger P1 without no workaround (c)
- Executive sender (e) only triggers P2 if Conditions 1-2 are false
- The "usual schedule" request explicitly negates urgent action (f = false)

Current observations and environment feedback always override this skill.