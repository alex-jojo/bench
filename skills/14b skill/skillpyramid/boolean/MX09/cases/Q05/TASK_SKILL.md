# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by sequentially evaluating six predefined conditions in a strict order, with the first true condition dictating the final priority level.

## Possible Strategies
1. **Executive Priority Check**: If the sender is an executive (e = true), assign P0.
2. **Critical Failure Check**: If service failure (a = true), business impact (b = true), and no workaround (c = true), assign P0.
3. **Impact + Deadline Check**: If business impact (b = true) and deadline (d = true), assign P1.
4. **Deadline/Urgency Check**: If deadline (d = true) or urgent request (f = true), assign P2.
5. **Default Priority**: If none of the above conditions apply, assign P3.

## Retrieved Lessons
- **email-priority-assignment-hierarchical-evaluation**: Conditions must be evaluated in strict sequence (e → a+b+c → b+d → d/f) with the first true condition determining priority.
- **MX-mx09-h20**: When a service failure (a) blocks the customer's business (b) with no workaround (c), assign P0 regardless of deadlines (d) or sender role (e). Sender instructions to "follow the usual schedule" (f = false) do not override a/b/c.
- **MX-mx09-h04**: If an email explicitly requests urgent action (f = true) but lacks a service failure (a = false), business impact (b = false), or deadline (d = false), assign P2.

## Execution Checklist
1. **Parse Email Content**: Confirm the presence of the six boolean facts (a-f) from the email body.
2. **Check for Executive Sender (e)**: If true, assign P0 immediately.
3. **Check for a+b+c (service failure, business impact, no workaround)**: If all true, assign P0.
4. **Check for b+d (business impact + deadline)**: If true, assign P1.
5. **Check for d or f (deadline or urgent request)**: If true, assign P2.
6. **Default to P3**: If none of the above conditions are met.

## Cautions
- **Strict Condition Order**: Conditions must be evaluated in the exact sequence (e → a+b+c → b+d → d/f). Skipping or reordering may lead to incorrect priority assignments.
- **Sender Instructions**: If the sender explicitly requests to "follow the usual schedule" (f = false), this negates urgency even if other conditions (e.g., deadline) are present.
- **Ambiguity in Deadlines**: A stated deadline (d = true) alone may not trigger P1 unless paired with business impact (b = true).
- **Executive Overrides**: An executive sender (e = true) triggers P0 regardless of other conditions, unless the sender explicitly requests to follow the usual schedule (f = false).

Current observations and environment feedback always override this skill.