---
name: mx-mx03-h06
description: |
  Evaluates email priority using the condition-evaluation-priority skill for accurate priority assignment
---

# Email Priority Evaluation

## Purpose
Determines the correct priority level (P0-P3) for an email using the standardized condition evaluation framework.

## When to Use
When assessing email urgency from Yue Lin, the Chief Operating Officer, which includes facts about no workaround (c), deadline (d), executive sender (e), and urgent request (f).

## Inputs / Expected Context
- a (service failure)
- b (customer business affected)
- c (no workaround)
- d (deadline)
- e (executive sender)
- f (urgent request)

## Workflow
[reuse skill: condition-evaluation-priority | when: email priority evaluation | provides: standardized condition checking]

## Verification
Confirm the priority level matches the first true condition in the evaluation order. Ensure P0 is assigned when c (no workaround) is true.

## Constraints / Guardrails
- Must use the condition-evaluation-priority skill for consistent priority determination.
- No manual condition checking should be performed after delegating to the reusable skill.

## Output
Priority level (P0, P1, P2, or P3) based on the first true condition in the evaluation order.
