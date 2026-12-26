---
name: mx-mx06-h15
description: |
  Applies standardized condition-evaluation logic to determine email priority levels (P0-P3)
---

**Priority Determination**  
[reuse skill: condition-evaluation-logic | when: email priority evaluation | provides: P0-P3 prioritization]

## Purpose
Applies standardized condition-evaluation logic to determine email priority levels (P0-P3) based on service failure, customer impact, and urgent request conditions.

## When to Use
- When assessing email priority according to organizational policy
- When conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request) are present

## Inputs / Expected Context
- a: Service failure reported
- b: Customer business affected
- c: No workaround available
- d: Stated deadline
- e: Executive sender
- f: Explicit urgent request

## Workflow
1. [reuse skill: condition-evaluation-logic | when: priority calculation | provides: sequential condition checking]
2. Follow the standardized workflow from the referenced skill to determine priority level

## Verification
- Confirm priority level matches the first true condition from the referenced skill
- Validate that conditions are evaluated in sequence as defined in the referenced skill
- Ensure default P3 is used when all conditions are false

## Constraints / Guardrails
- Must use the referenced condition-evaluation logic for priority determination
- Conditions must be evaluated in strict order as defined in the referenced skill
- Priority mapping: P0 > P1 > P2 > P3
- Cannot override the referenced skill's condition-checking sequence
