---
name: mx-mx12-h03
description: |
  Determines email priority using shared condition evaluation and additional urgency checks.
---

# MX-mx12-h03 Priority Evaluation

## Purpose
Evaluates email priority by first checking for service failure with customer impact or no workaround (P0), then assessing urgency based on deadlines or executive requests.

## When to Use
When determining email priority under the organization's policy, after verifying service failure, customer impact, and workaround availability.

## Inputs / Expected Context
- a: Service failure reported
- b: Customer's business is affected
- c: No workaround available
- d: Deadline stated
- e: Sender is an executive
- f: Explicit urgent request

## Workflow
1. [reuse skill: evaluate-condition-1 | when: a and b or c | provides: check for P0]
   - If P0 is returned, assign **P0**
2. Else, check if a deadline (d) is stated:
   - If true, assign **P1**
3. Else, check if sender is executive (e) or urgent request (f):
   - If true, assign **P2**
4. Else, assign default **P3**

## Verification
Confirm P0 is assigned when (a AND b) OR c is true. Verify P1 for deadlines, P2 for executive/urgent requests, and P3 otherwise.

## Constraints / Guardrails
- This skill relies on evaluate-condition-1 for P0 determination
- Prioritizes P0 over other conditions
- Only evaluates additional urgency factors when P0 conditions are not met

## Output
Priority level (P0, P1, P2, or P3) based on the evaluation criteria
