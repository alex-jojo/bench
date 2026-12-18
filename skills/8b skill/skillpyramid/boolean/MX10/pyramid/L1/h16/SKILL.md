---
name: mx-mx10-h16
description: |
  Determines email priority by reusing structured condition-checking logic for priority assessment
---

## Purpose
Determines email priority by reusing structured condition-checking logic for priority assessment.

## When to Use
- When assessing email urgency based on organizational policy
- When prioritizing tasks using standardized condition evaluation

## Inputs / Expected Context
- Email content with potential conditions (a, b, c, d, e, f)
- Priority levels (P0-P3) as defined by policy

## Workflow
1. [reuse skill: condition-evaluation-for-priority-assignment | when: email priority evaluation | provides: structured condition-checking logic]
2. Use returned priority level (P0-P3) for task prioritization

## Verification
- Confirm priority aligns with first true condition in evaluation order
- Validate default P3 when all conditions are false
- Verify P2 assignment when no workaround (c) is present and executive sender (e) status does not override absence of urgency (f) or deadlines (d)

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c → d → e → f)
- Deadline (d) and urgent request (f) only override if earlier conditions are false
- Executive status (e) and urgent request (f) do not override service failure (a)
- Delegates to condition-evaluation-for-priority-assignment for core logic implementation

## Output
- Priority level (P0, P1, P2, or P3) based on condition evaluation
