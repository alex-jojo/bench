# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency levels (P0-P3) based on a structured evaluation of six conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) in a predefined order.

## Possible Strategies
Evaluate conditions in strict hierarchical order:
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → Assign **P0**
2. Check if deadline (d) is stated, or business impact (b) + no workaround (c), or sender is executive (e) or urgent request (f) is present → Assign **P1**
3. Check if sender is executive (e), urgent request (f), or deadline (d) is present → Assign **P2**
4. Default to **P3** if none of the above conditions are met

## Retrieved Lessons
- **email-priority-hierarchical-evaluation**: Confirms strict hierarchical evaluation of conditions (a-f) is required, with P0 overriding all lower priorities.
- **MX-mx11-h11**: Highlights that even if a is true, P0 may not be assigned if higher conditions (like d) are misinterpreted.
- **MX-mx11-h16**: Emphasizes that "follow usual schedule" (¬f) reduces urgency and that b + d can trigger P1 without a.

## Execution Checklist
1. Parse email content for presence of facts a-f:
   - a = Service failure (true in this case)
   - b = Business affected (false)
   - c = No workaround (false)
   - d = Deadline stated (true)
   - e = Executive sender (true)
   - f = Urgent request (false)
2. Evaluate condition 1: a AND b AND c → false
3. Evaluate condition 2: d OR (b AND c) OR (e OR f) → true (due to d and e)
4. Assign P1 based on condition 2 being true
5. Skip lower conditions since first true condition was applied

## Cautions
- Conditions must be evaluated in strict order; P0 overrides all lower priorities
- Deadline (d) always counts regardless of proximity
- "Follow usual schedule" explicitly negates urgent request (f)
- If P0 is not applied when a is true, revisit condition hierarchy

Current observations and environment feedback always override this skill.