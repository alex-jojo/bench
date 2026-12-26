# Email Priority Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by evaluating service failures, business impact, deadlines, executive involvement, and urgency requests in a strict hierarchical order.

## Possible Strategies
1. Check for service failure (a) first - if true, assign P0
2. If no service failure, check for business impact with no workaround (b AND c) or deadline (d) - if true, assign P1
3. If no higher conditions met, check for executive sender with urgent request (e AND f) - if true, assign P2
4. Default to P3 if none of the conditions apply

## Retrieved Lessons
- The condition-based-email-priority-assignment skill establishes that service failure (a) alone triggers P0
- The hierarchical-email-priority-rule-system confirms deadline (d) alone is sufficient for P1
- MX-mx07-h13 demonstrates that deadline (d) + urgent request (f) together can trigger P0, but service failure (a) takes precedence

## Execution Checklist
1. [Check for service failure] Look for explicit mention of service failure in email body
2. [Check for business impact/deadline] If no service failure, check if (business impact AND no workaround) OR deadline is stated
3. [Check for executive urgency] If no higher conditions met, check if sender is executive AND explicitly requests urgent action
4. [Default to P3] If none of the above conditions are met, assign P3

## Cautions
- Must ensure each of the six facts (a-f) is used exactly once across conditions
- Service failure (a) takes precedence over all other conditions
- Executive sender (e) without urgent request (f) does not trigger P2
- Deadline (d) alone is sufficient for P1 but not P0

Current observations and environment feedback always override this skill.