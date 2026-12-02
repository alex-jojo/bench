---
name: mx-mx06-h19
description: |
  Prioritizes emails based on condition evaluation logic using shared workflow
---

# Email Priority Determination

## Purpose
Assigns email priority (P0-P3) using shared condition evaluation logic for consistent priority determination

## When to Use
- When determining email priority according to organizational policy
- When conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request) are present

## Inputs / Expected Context
- a: Service failure reported
- b: Customer business affected
- c: No workaround available
- d: Stated deadline
- e: Executive sender
- f: Explicit urgent request

## Workflow
[reuse skill: condition-evaluation-logic | when: priority evaluation | provides: condition-based prioritization]

1. Evaluate conditions using the shared priority logic
2. Follow the sequential condition-checking workflow from the referenced skill
3. Use P0-P3 based on first true condition as defined in the shared skill

## Verification
- Confirm priority level matches first true condition from the shared logic
- Validate that conditions are evaluated in sequence as defined
- Ensure default P3 is used when all conditions are false

## Constraints / Guardrails
- Must use the shared condition-evaluation-logic skill for priority determination
- Cannot override the sequential condition-checking workflow
- Priority mapping: P0 > P1 > P2 > P3

## Output
- Priority level (P0-P3) based on first true condition
