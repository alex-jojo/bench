---
name: mx-mx12-h10
description: |
  Prioritizes emails based on condition 1 evaluation and subsequent criteria
---

# MX-mx12-h10 Priority Evaluation

## Purpose
Determines email priority by first evaluating condition 1 through a reusable skill, then applying secondary criteria.

## When to Use
When assessing email priority under the organization's policy. Delegates condition 1 evaluation to a shared skill.

## Inputs / Expected Context
- Email content with potential condition indicators (a, b, c, d, e, f)
- Current priority assignment state

## Workflow
1. [reuse skill: evaluate-condition-1 | when: condition 1 evaluation | provides: P0 trigger]
2. If condition 1 triggers P0, finalize priority as P0
3. If condition 1 is false, evaluate subsequent conditions (d, e, f) in order
4. If all conditions are false, default to P3

## Verification
Confirm P0 is assigned when (a AND b) OR c is true via the shared skill. Ensure secondary conditions (d, e, f) are evaluated sequentially when condition 1 is false.

## Constraints / Guardrails
- Must delegate condition 1 evaluation to evaluate-condition-1
- Cannot modify the shared skill's logic or conditions
- Preserves original handling of secondary conditions (d, e, f)

## Output
Final priority label (P0, P1, P2, or P3) based on condition hierarchy
