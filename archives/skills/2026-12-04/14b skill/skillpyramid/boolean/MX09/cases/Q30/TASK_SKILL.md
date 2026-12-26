# Email Priority Evaluation Hierarchy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on organizational policy using hierarchical condition evaluation.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check if service failure (a), business impact (b), and no workaround (c) all exist → P0
2. If not, check if deadline (d) or executive sender (e) exists → P1
3. If not, check if urgent request (f) exists → P2
4. Default to P3 if none apply

## Retrieved Lessons
- **email-priority-evaluation-hierarchy**: Service failure + business impact + no workaround hierarchy takes precedence over all other conditions.
- **MX-mx09-h08**: When a is false, deadline (d) triggers P2, but when a is true, P0 takes precedence.
- **MX-mx09-h02**: Deadlines (d) with no urgent request (¬f) map to P1, but urgent requests (f) override this if higher conditions are false.

## Execution Checklist
1. **Check for P0**: Confirm if the email reports service failure (a), business impact (b), and no workaround (c) are all true.
   - In this case: a (service failure) = true, b (business impact) = true, c (no workaround) = true → Assign **P0**
2. **If P0 not met**, check for P1: Confirm if deadline (d) or executive sender (e) is present.
   - In this case: d (deadline) = true, e (executive sender) = true → Would assign P1 if P0 conditions were false
3. **If P1 not met**, check for P2: Confirm if urgent request (f) is explicitly made.
   - In this case: f (urgent request) = true → Would assign P2 if higher conditions were false
4. **Default to P3** if none of the above apply.

## Cautions
- Always evaluate conditions in strict order (P0 > P1 > P2 > P3). Higher conditions override lower ones.
- Urgent requests (f) only trigger P2 when no higher conditions are met.
- Deadlines (d) or executive senders (e) trigger P1 only when P0 conditions are false.
- Explicit non-urgent instructions (e.g., "follow the usual schedule") may override urgency signals, but this requires additional policy clarification.

Current observations and environment feedback always override this skill.