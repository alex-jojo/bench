---
name: mx-mx08-h20
description: |
  Determines email priority using shared evaluation logic
---

### Skill:  
[reuse skill: evaluate-priority-conditions | when: email priority evaluation | provides: P0-P3 prioritization]

## Purpose
Determines email priority by evaluating conditions against the shared prioritization logic.

## When to Use
- When determining priority for an email based on service failure, customer impact, deadlines, executive senders, or urgent requests.

## Inputs / Expected Context
- Facts: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
1. Evaluate conditions using the shared prioritization logic
2. Return the determined priority level (P0-P3)

## Verification
- Confirm priority matches the shared evaluation logic
- Validate output aligns with condition order and fact presence

## Constraints / Guardrails
- Must use the shared evaluation logic exactly as defined
- Cannot override condition evaluation order
- Maintains original priority mapping (P0-P3) based on shared logic

## Output
- Priority level: P0, P1, P2, or P3 based on shared condition evaluation
