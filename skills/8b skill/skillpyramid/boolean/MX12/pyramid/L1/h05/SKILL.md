---
name: mx-mx12-h05
description: |
  Prioritizes emails based on service failure, customer impact, deadlines, and executive sender, leveraging shared condition checks for P0.
---

# MX-mx12-h05 Priority Assignment

## Purpose
Assigns email priority based on service failure, customer impact, deadlines, and executive sender, leveraging shared condition checks for P0.

## When to Use
When evaluating email priority under the policy's condition hierarchy. This skill delegates condition checks to a shared atomic skill.

## Inputs / Expected Context
- a: Service failure reported
- b: Customer's business is affected
- c: No workaround available
- d: Deadline stated
- e: Sender is an executive
- f: Urgent or immediate action requested

## Workflow
1. [reuse skill: evaluate-condition-1 | when: a, b, c | provides: P0 check]
2. If P0 is assigned, return P0
3. Else, check if deadline (d) is present → assign P2
4. Else, check if sender is executive (e) → assign P1
5. Else, check if urgent request (f) is present → assign P1
6. Else, default to P3

## Verification
Confirm P0 is assigned when (a AND b) OR c is true via shared skill. Ensure P3 is assigned when no higher conditions apply.

## Constraints / Guardrails
- Relies on shared condition evaluation for P0
- Prioritizes deadlines and executives over standard service failure rules
- Preserves original priority logic with condition hierarchy

## Output
P0 if (a AND b) OR c is true; otherwise P2, P1, or P3 based on remaining conditions
