# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) based on a structured evaluation of six conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) in a predefined order.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check for service failure + business impact + no workaround (P0)
2. Check for deadline or business impact + no workaround or executive/urgent request (P1)
3. Check for executive/urgent request or deadline (P2)
4. Default to P3 if all conditions fail

## Retrieved Lessons
- **email-priority-hierarchical-evaluation**: Provides the hierarchical evaluation framework with explicit condition order.
- **MX-mx11-h11**: Clarifies that a stated deadline always counts, regardless of proximity, and urgency requests must be explicitly worded.
- **MX-mx11-h18**: Emphasizes that workaround availability (c) invalidates P0 conditions and shifts evaluation to deadline/executive checks.

## Execution Checklist
1. **Check Condition 1 (a AND b AND c):** 
   - If service failure (a), business impact (b), and no workaround (c) are all true → Assign **P0**.
2. **Check Condition 2 (d OR (b AND c) OR (e OR f)):** 
   - If a deadline (d) is stated, or business impact (b) + no workaround (c), or sender is executive (e) or urgent request (f) is present → Assign **P1**.
3. **Check Condition 3 (e OR f OR d):** 
   - If sender is executive (e), urgent request (f), or deadline (d) is present → Assign **P2**.
4. **Default (all conditions false):** 
   - Assign **P3** if none of the above conditions are met.

## Cautions
- **Order matters:** Lower conditions (P0) must be checked before higher ones (P1/P2). 
- **Deadline (d) ambiguity:** A stated deadline always counts, regardless of proximity.
- **Urgent request (f) exclusion:** A request to "follow the usual schedule" negates f.
- **Workaround availability (c):** Presence of a workaround invalidates P0 conditions and shifts evaluation to P1/P2 checks.

Current observations and environment feedback always override this skill.