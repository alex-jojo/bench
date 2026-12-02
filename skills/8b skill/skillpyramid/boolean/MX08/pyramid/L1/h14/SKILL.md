---
name: MX-mx08-h14
description: |
  Determines email priority using shared condition evaluation logic
---

# Email Priority Determination

## Purpose
Evaluates email priority by reusing shared condition evaluation logic to determine P0-P3 based on service failure, customer impact, deadlines, and urgent requests.

## When to Use
- When determining priority for an email with confirmed service failure, customer impact, or urgent requirements

## Inputs / Expected Context
- Facts: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
[reuse skill: evaluate-priority-conditions | when: email priority evaluation | provides: condition-based prioritization]

## Verification
- Confirm priority matches the first true condition in the ordered list
- Validate default P3 when all conditions are false

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- Executive (e) and urgent (f) flags only influence priority if earlier conditions are false
- Deadlines (d) are secondary to service failures (a) and customer impact (b)

## Output
- Priority level: P0, P1, P2, or P3 based on condition evaluation
