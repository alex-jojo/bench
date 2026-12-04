# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign urgency levels (P0-P3) to emails based on a structured evaluation of six conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) in a predefined order.

## Possible Strategies
Evaluate conditions in sequence:
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → Assign P0.
2. Check if deadline (d) is stated, or business impact (b) + no workaround (c), or sender is executive (e) or urgent request (f) is present → Assign P1.
3. Check if sender is executive (e), urgent request (f), or deadline (d) is present → Assign P2.
4. Default to P3 if none of the above conditions are met.

## Retrieved Lessons
- **email-priority-hierarchical-evaluation** provides the condition evaluation framework.
- **MX-mx11-h11** highlights that a stated deadline (d) always counts, regardless of proximity.
- **MX-mx11-h14** clarifies that a workaround (c) availability may override urgency (f) unless explicitly stated.
- **MX-mx11-h18** confirms that the presence of a workaround (c) invalidates P0 conditions and shifts evaluation to deadlines (d) and executive status (e).

## Execution Checklist
1. **Check Condition 1 (a AND b AND c):**
   - Confirm service failure (a) is true.
   - Confirm business impact (b) is true.
   - Confirm no workaround (c) is true.
   - If all true → Assign **P0**.

2. **Check Condition 2 (d OR (b AND c) OR (e OR f)):**
   - Confirm deadline (d) is stated.
   - If true → Assign **P1**.
   - If false, check if business impact (b) and no workaround (c) are true.
   - If true → Assign **P1**.
   - If false, check if sender is executive (e) or urgent request (f) is present.
   - If true → Assign **P1**.

3. **Check Condition 3 (e OR f OR d):**
   - If sender is executive (e) or urgent request (f) is present or deadline (d) is stated → Assign **P2**.

4. **Default (all conditions false):**
   - Assign **P3** if none of the above conditions are met.

## Cautions
- **Order matters:** Lower conditions (P0) must be checked before higher ones (P1/P2).
- **Deadline (d) ambiguity:** A stated deadline always counts, regardless of proximity.
- **Urgent request (f) exclusion:** A request to "follow the usual schedule" negates f.
- **Workaround (c) impact:** A workaround availability (c = true) invalidates P0 and shifts to P1/P2 conditions.
- **Executive sender (e):** Even if e is true, if f is false (e.g., "follow usual schedule"), f does not trigger P1/P2.

Current observations and environment feedback always override this skill.