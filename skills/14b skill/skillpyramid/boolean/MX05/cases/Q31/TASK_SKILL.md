# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by sequentially evaluating conditions: service failure + business impact + workaround availability, then workaround or deadline, then executive sender or urgent request.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check if service failure (a), business impact (b), and workaround exists (¬c) → P0
2. Check if no workaround (c) or deadline (d) → P1
3. Check if executive sender (e) or urgent request (f) → P2
4. Default to P3 if none apply

## Retrieved Lessons
- From `email-priority-evaluation-framework`: P0 requires all three conditions (a, b, ¬c) to be true
- From `priority-evaluation-ordered-conditions`: Deadlines (d) alone trigger P1 even without c
- From `Service-Failure-Business-Impact-No-Workaround-P0`: P0 is highest priority but only applies when a, b, and ¬c are all true
- From `MX-mx05-h15`: When a is false but b is true and c is false, deadline (d) triggers P1

## Execution Checklist
1. Confirm a (service failure) is false - service is running normally
2. Confirm b (business impact) is true - customer work is blocked
3. Confirm c (no workaround) is false - workaround is available
4. Confirm d (deadline) is true - delivery must be completed by 10/10 09:00
5. Since (c ∨ d) is true, assign P1
6. Do not evaluate e (executive sender) or f (urgent request) as lower-priority conditions

## Cautions
- Strictly follow evaluation order: P0 → P1 → P2 → P3
- Deadline (d) alone triggers P1 even without c
- Executive sender (e) and urgent request (f) only trigger P2 if no higher conditions match
- Sender requested usual schedule (f is false) so urgency request does not apply

Current observations and environment feedback always override this skill.