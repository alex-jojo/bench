---
name: mx-mx06-h17
description: |
  Determines email priority by reusing condition-evaluation-logic for standardized condition checking
---

# MX-MX06-H17 Priority Determination

## Purpose
Identifies email priority (P0-P3) by delegating condition evaluation to the standardized condition-evaluation-logic skill

## When to Use
- When determining priority for emails with potential service failures, deadlines, or executive involvement
- When conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request) are present

## Inputs / Expected Context
- a: Service failure reported
- b: Customer business affected
- c: No workaround available
- d: Stated deadline
- e: Executive sender
- f: Explicit urgent request

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f are present | provides: priority level]
2. Return the determined priority level (P0-P3)

## Verification
- Confirm priority level matches the output of condition-evaluation-logic
- Validate that conditions are evaluated in sequence as defined
- Ensure the priority mapping (P0 > P1 > P2 > P3) is preserved

## Constraints / Guardrails
- Must use the condition-evaluation-logic skill for condition checking
- Conditions must be evaluated in strict order as defined
- Priority mapping: P0 > P1 > P2 > P3
- Default P3 only applies when all conditions are false
