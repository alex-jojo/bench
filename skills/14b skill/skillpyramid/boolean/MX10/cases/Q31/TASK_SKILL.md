# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a three-stage condition hierarchy based on organizational policy.

## Possible Strategies
Evaluate conditions in strict order:
1. Check for service failure + business impact + deadline (a AND b AND d) → P0
2. Check for deadline (d) or executive sender (e) → P1
3. Check for urgent request (f) or no workaround (c) → P2
Default to P3 if none apply

## Retrieved Lessons
- **email-priority-evaluation-logic**: Provides structured evaluation framework with explicit condition hierarchy
- **MX-mx10-h02**: Confirms deadline (d) alone can trigger P1 when combined with other conditions
- **MX-mx10-h04**: Validates that (b AND d) without a service failure still triggers P1 via condition 2
- **MX-mx10-h20**: Clarifies that (c OR d) triggers P1, and explicit urgency (f) only applies if higher conditions fail

## Execution Checklist
1. Confirm service status (a): "internal processing service is running normally" → a = false
2. Check business impact (b): "customer's work is blocked" → b = true
3. Verify workaround availability (c): "workaround is available" → c = false
4. Identify deadline (d): "delivery must be completed by 09:00 on November 10" → d = true
5. Check sender role (e): "Project Specialist" ≠ executive → e = false
6. Confirm urgency request (f): "follow up on the usual schedule" → f = false

Apply conditions in order:
- Condition 1 (a AND b AND d): false (a is false)
- Condition 2 (e OR d): true (d is true) → Assign P1
- No need to check Condition 3

## Cautions
- Strictly follow condition evaluation order - lower conditions must not override earlier ones
- Deadline (d) alone can trigger P1 if higher conditions fail
- Explicit urgency (f) only applies if no higher conditions are met
- Sender role (e) is not executive in this case but deadline (d) still triggers P1

Current observations and environment feedback always override this skill.