# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a structured evaluation of six conditions (a-f) in a predefined order.

## Possible Strategies
Evaluate conditions in sequence:
1. Check if a (service failure), b (business impact), and c (no workaround) are all true → P0
2. Check if d (deadline), or (b AND c), or (e OR f) is true → P1
3. Check if e (executive sender), f (urgent request), or d (deadline) is true → P2
4. Default to P3 if none apply

## Retrieved Lessons
- **email-priority-hierarchical-evaluation**: Confirms condition hierarchy: P0 > P1 > P2 > P3. Deadline (d) always counts regardless of proximity.
- **MX-mx11-h11**: Clarifies that a service failure (a) alone may not trigger P0 if other conditions are present. Deadline (d) takes precedence in some cases.
- **MX-mx11-h20**: Emphasizes that P0 requires a (service failure) AND b (business impact) AND c (no workaround). A or f alone triggers P2, not P0.

## Execution Checklist
1. **Parse email content** to identify facts:
   - a = service failure (false in this case)
   - b = business impact (true)
   - c = no workaround (true)
   - d = deadline (true)
   - e = executive sender (true)
   - f = urgent request (false)
2. **Evaluate Condition 1**: (a AND b AND c) → false (a is false)
3. **Evaluate Condition 2**: (d OR (b AND c) OR (e OR f)) → true (d is true)
4. **Assign P1** based on Condition 2
5. **Verify**: No higher condition (P0) applies, deadline (d) is explicitly stated, and sender is executive (e) but not urgent (f)

## Cautions
- Strictly follow condition evaluation order (P0 > P1 > P2 > P3)
- Deadline (d) is always counted, even if distant
- "Follow usual schedule" explicitly negates urgent request (f)
- Executive sender (e) alone does not trigger P0 unless paired with a and b

Current observations and environment feedback always override this skill.