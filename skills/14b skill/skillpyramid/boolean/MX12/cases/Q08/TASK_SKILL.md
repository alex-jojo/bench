# Email Priority Hierarchy Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a strict hierarchical evaluation of service status, customer impact, workaround availability, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check if (a AND b AND c) → P0
2. Check if (b AND e) → P1
3. Check if (c AND f) → P2
4. Check if (d AND e) → P1
5. Check if f → P0
6. Default to P3 if no conditions match

## Retrieved Lessons
- From MX-mx12-h14: (d AND e) does not guarantee P0 without service failure (a)
- From MX-mx12-h02: A deadline (d) alone does not justify P2 without service/customer impact
- From MX-mx12-h10: Executive (e) + urgent request (f) + customer impact (b) + no workaround (c) triggers P0

## Execution Checklist
1. Check if service failure (a) is reported
2. If a is false, check if (b AND e) is true (customer impact + executive sender)
3. If not, check if (c AND f) is true (workaround available + urgent request)
4. If not, check if (d AND e) is true (deadline + executive sender)
5. If not, check if f is true (urgent request)
6. If none are true, assign default P3

## Cautions
- Conditions must be evaluated in strict sequence
- A deadline (d) without service failure (¬a) or customer impact (¬b) does not justify higher priority
- Executive sender (e) alone does not override other conditions without additional urgency triggers
- Workaround availability (c) and deadline (d) interact differently with urgency requests (f)

Current observations and environment feedback always override this skill.