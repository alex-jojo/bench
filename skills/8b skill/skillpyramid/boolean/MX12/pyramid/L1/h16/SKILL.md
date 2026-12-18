---
name: mx-mx12-h16
description: |
  Assigns email priority based on policy conditions, delegating condition evaluation to a shared atomic skill.
---

# MX-mx12-h16 Priority Assignment

## Purpose
Determines email priority by delegating condition evaluation to a shared atomic skill, then applying default rules when conditions are unmet.

## When to Use
When evaluating email priority under the policy's condition hierarchy. Delegates condition checks to a shared skill.

## Inputs / Expected Context
- a: Service failure reported
- b: Customer's business is affected
- c: No workaround available
- d: Deadline stated
- e: Sender is executive
- f: Urgent request explicitly stated

## Workflow
1. [reuse skill: evaluate-condition-1 | when: (a AND b) OR c | provides: P0 trigger check]
2. If evaluate-condition-1 returns P0, assign P0
3. If (a AND b) OR c is false, check if d is true (deadline) → assign P1
4. If d is false, check if e is true (executive sender) → assign P2
5. If all conditions are false, assign P3

## Verification
Confirm P0 is assigned when (a AND b) OR c is true via shared skill. Ensure P1 is assigned for deadlines, P2 for executives, and P3 as default when all conditions fail.

## Constraints / Guardrails
- Must delegate condition checks to evaluate-condition-1
- Default P3 applies when all conditions fail
- Executive sender (e) triggers P2 if other conditions are unmet
- No priority override for deadlines or executives beyond their respective tiers

## Output
P0 if (a AND b) OR c is true; P1 for stated deadlines; P2 for executive senders; P3 as default
