---
name: mx08-h19-priority
description: |
  Determines email priority using the shared condition evaluation logic
---

# Email Priority Evaluation

## Purpose
Evaluates email priority by leveraging the shared condition evaluation logic to determine P0-P3 based on service failure, customer impact, deadlines, executive senders, and urgent requests.

## When to Use
- When determining priority for an email with explicit urgent request (f) and customer impact (b)

## Inputs / Expected Context
- Facts: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
[reuse skill: evaluate-priority-conditions | when: email priority evaluation | provides: condition-based prioritization]

## Verification
- Confirm priority matches the condition evaluation hierarchy
- Validate P2 assignment when urgent request (f) is true

## Constraints / Guardrails
- Follows strict condition evaluation order from evaluate-priority-conditions
- Maintains original logic where urgent request (f) overrides customer impact (b)

## Output
- Priority level: P2 when urgent request (f) is true
