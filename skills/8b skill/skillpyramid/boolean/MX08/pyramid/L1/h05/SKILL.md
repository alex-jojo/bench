---
name: mx-priority-evaluation
description: |
  Determines email priority using shared condition evaluation logic
---

# Email Priority Evaluation

## Purpose
Evaluates email priority by delegating to shared condition evaluation logic to determine P0-P3 based on service failure, customer impact, deadlines, executive senders, and urgent requests.

## When to Use
- When determining priority for an email that may involve service failures, customer impact, deadlines, executive senders, or urgent requests.

## Inputs / Expected Context
- Facts: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
[reuse skill: evaluate-priority-conditions | when: priority evaluation | provides: ordered condition checking]
1. Delegates to shared priority evaluation logic
2. Follows strict condition order: a → (b AND c) → (d OR e OR f)
3. Defaults to P3 if all conditions are false

## Verification
- Confirm priority matches the first true condition in the ordered list
- Validate default P3 when all conditions are false

## Constraints / Guardrails
- Must use the shared evaluation logic from evaluate-priority-conditions
- Cannot reimplement condition checking locally
- Maintains strict condition evaluation order from the shared skill

## Output
- Priority level: P0, P1, P2, or P3 based on condition evaluation
