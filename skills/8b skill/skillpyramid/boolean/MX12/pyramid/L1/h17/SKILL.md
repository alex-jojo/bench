---
name: mx-mx12-h17
description: |
  Evaluates email priority using shared condition 1 logic for P0 determination, then applies specific condition 2 and 3 rules.
---

# Skill for H17 with Condition 1 Reuse

## Purpose
Evaluates email priority using shared condition 1 logic for P0 determination, then applies specific condition 2 and 3 rules.

## When to Use
When evaluating email priority under the policy's condition hierarchy with shared condition 1 logic.

## Inputs / Expected Context
- a: Service failure reported
- b: Customer's business is affected
- c: No workaround available
- d: Deadline stated
- e: Executive sender
- f: Urgent/Immediate action requested

## Workflow
1. [reuse skill: evaluate-condition-1 | when: (a AND b) OR c | provides: P0 determination]
2. If P0 is assigned, finalize priority as P0
3. If not, check if (c OR d) is true for P1
4. If not, check if (e OR f) is true for P2
5. If none apply, default to P3

## Verification
Confirm P0 is assigned when (a AND b) OR c is true via evaluate-condition-1. Ensure P1/P2/P3 follow condition order when condition 1 is false.

## Constraints / Guardrails
- Must use evaluate-condition-1 for condition 1 evaluation
- Condition 2 (c OR d) only applies when condition 1 is false
- Condition 3 (e OR f) only applies when conditions 1 and 2 are false
- Maintains original priority hierarchy logic
