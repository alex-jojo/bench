---
name: condition-evaluation-logic
description: |
  Evaluates email priority conditions (a-f) in sequence to determine P0-P3 priority levels
---

# Condition Evaluation Logic

## Purpose
Determines email priority (P0-P3) by sequentially evaluating service failure, customer impact, deadline, executive sender, and urgent request conditions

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
[reuse skill: condition-evaluation-logic | when: priority evaluation | provides: condition sequence checking]
1. Check if (a AND b) OR c → P0
2. If false, check if (d AND e) OR f → P1
3. If false, check if e OR f → P2
4. If all false, use default P3

## Verification
- Confirm priority level matches first true condition
- Validate that conditions are evaluated in sequence
- Ensure default P3 is used when all conditions are false

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- Each condition uses unique facts from a-f
- Default P3 only applies when all conditions are false
- Priority mapping: P0 > P1 > P2 > P3

## Output
- Priority level (P0-P3) based on first true condition
