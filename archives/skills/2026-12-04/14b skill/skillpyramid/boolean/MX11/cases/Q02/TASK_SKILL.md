# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a structured evaluation of service failure, business impact, workaround availability, deadlines, sender role, and urgency requests in a predefined order.

## Possible Strategies
Evaluate the email against three ordered conditions:
1. **P0**: Service failure (a), business impact (b), and no workaround (c) all true.
2. **P1**: Deadline (d) is stated, or business impact (b) + no workaround (c), or sender is executive (e) or urgent request (f) is present.
3. **P2**: Sender is executive (e), urgent request (f), or deadline (d) is present.
4. **Default (P3)**: If none of the above conditions are met.

## Retrieved Lessons
- **email-priority-hierarchical-evaluation**: Confirms the need to strictly follow the condition hierarchy, with P0 overriding all lower priorities.
- **MX-mx11-h11**: Highlights that even if a service failure (a) is present, the correct priority may depend on other conditions (e.g., deadlines or urgency requests).
- **MX-mx11-h08**: Clarifies that a service failure (a) alone does not justify P0 unless business impact (b) and no workaround (c) are also true.

## Execution Checklist
1. **Check for P0**: Confirm if all of a (service failure), b (business impact), and c (no workaround) are true.
2. **Check for P1**: If d (deadline) is stated, or if b (business impact) and c (no workaround) are both true, or if e (executive sender) or f (urgent request) is present.
3. **Check for P2**: If e (executive sender), f (urgent request), or d (deadline) is present.
4. **Default to P3**: If none of the above conditions are met.

## Cautions
- **Order matters**: P0 must be checked before P1, P1 before P2, and P3 only if all conditions fail.
- **Deadline (d) ambiguity**: A stated deadline always counts, regardless of proximity.
- **Urgent request (f) exclusion**: A request to "follow the usual schedule" negates f.
- **Service failure (a) alone is insufficient for P0**: Requires business impact (b) and no workaround (c) to be true.

Current observations and environment feedback always override this skill.