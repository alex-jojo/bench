---
name: mx-mx12-h18
description: |
  Determines email priority using condition evaluation delegation
---

# Email Priority Evaluation

## Purpose
Assigns priority based on service failure, customer impact, or workaround availability using a reusable condition check.

## When to Use
When evaluating email priority under the policy's condition hierarchy. Delegates Condition 1 evaluation to a shared atomic skill.

## Inputs / Expected Context
- a: Service failure reported
- b: Customer's business is affected
- c: No workaround available
- d: Deadline stated
- e: Executive sender
- f: Urgent action request

## Workflow
1. [reuse skill: evaluate-condition-1 | when: Condition 1 check | provides: P0 determination]
2. If Condition 1 returns P0, assign P0 priority
3. If Condition 1 returns false, check for deadline (d) → assign P1
4. If no deadline, check for executive sender (e) + urgent request (f) → assign P2
5. If none apply, assign default P3

## Verification
Confirm P0 is assigned when (a AND b) OR c is true via the delegated skill. Ensure other conditions (d, e/f) are evaluated sequentially.

## Constraints / Guardrails
- Must delegate Condition 1 evaluation to the shared skill
- Maintains original priority hierarchy order
- Preserves default P3 assignment when no conditions apply
- Does not handle deadline (d) or executive (e/f) evaluations directly

## Output
Priority level (P0-P3) based on condition evaluation hierarchy
