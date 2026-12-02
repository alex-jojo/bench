---
name: mx-email-priority-evaluation
description: |
  Determines email priority using shared condition evaluation logic
---

# Email Priority Evaluation

## Purpose
Evaluates email priority by checking conditions in order, with the first true condition determining the priority level.

## When to Use
- When determining priority for an email based on service failure, customer impact, deadlines, executive senders, or urgent requests.

## Inputs / Expected Context
- Facts: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
[reuse skill: evaluate-priority-conditions | when: email priority evaluation | provides: condition-based prioritization]

1. Check if **a (service failure)** is true → P0
2. Else check if **b (customer impact) AND c (no workaround)** → P1
3. Else check if **d (deadline) OR e (executive) OR f (urgent request)** → P2
4. Default to P3 if all conditions are false

## Verification
- Confirm priority matches the first true condition in the ordered list
- Validate default P3 when all conditions are false

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- Executive (e) and urgent (f) flags only influence priority if earlier conditions are false
- Deadlines (d) are secondary to service failures (a) and customer impact (b)

## Output
- Priority level: P0, P1, P2, or P3 based on condition evaluation
