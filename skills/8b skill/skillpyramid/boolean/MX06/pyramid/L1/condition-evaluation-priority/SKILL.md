---
name: condition-evaluation-priority
description: |
  Delegates email priority evaluation to shared condition-evaluation-logic skill
---

# Condition Evaluation Priority

## Purpose
Determines email priority (P0-P3) by delegating condition-checking to the shared condition-evaluation-logic skill

## When to Use
- When evaluating email priority according to organizational policy
- When conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request) are present

## Inputs / Expected Context
- a: Service failure reported
- b: Customer business affected
- c: No workaround available
- d: Stated deadline
- e: Executive sender
- f: Explicit urgent request

## Workflow
[reuse skill: condition-evaluation-logic | when: email priority evaluation | provides: P0-P3 priority levels]

## Verification
- Confirm priority level matches output from condition-evaluation-logic
- Validate that conditions are evaluated in sequence
- Ensure default P3 is used when all conditions are false

## Constraints / Guardrails
- Delegates condition evaluation to condition-evaluation-logic skill
- Maintains strict condition evaluation order
- Default P3 only applies when all conditions are false
- Priority mapping: P0 > P1 > P2 > P3

## Output
- Priority level (P0-P3) based on first true condition
