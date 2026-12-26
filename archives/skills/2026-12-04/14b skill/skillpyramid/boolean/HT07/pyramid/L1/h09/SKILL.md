---
name: HT-ht07-h09
description: |
  Determine hotel selection when all six facts (a, b, c, d, e, f) are true, with fallback to Qinglan Hotel via shared default-hotel-selection rule.
---

# Hotel Selection Rule for HT-ht07-h09

## Purpose
Identify the correct hotel when all six facts (a, b, c, d, e, f) are true, and delegate fallback selection to the shared default-hotel-selection skill when conditions a, b, c are false.

## When to Use
Triggered when evaluating hotel selection for scenarios where all six facts (a, b, c, d, e, f) are true, but the first condition (likely a AND b) applies.

## Inputs / Expected Context
- Evaluation status of conditions a, b, c, d, e, f
- Hotel selection process in the context of HT-ht07-h09's specific rules

## Workflow
1. Confirm all six facts (a, b, c, d, e, f) are true.
2. Apply the first condition (likely a AND b) to determine the hotel is not Yunbo Hotel.
3. If conditions a, b, c are false during evaluation, [reuse skill: default-hotel-selection | when: fallback | provides: Qinglan Hotel selection].

## Verification
- Validate that all six facts are explicitly true before applying the first condition.
- Confirm that the shared default rule is triggered only when conditions a, b, c are false.

## Constraints / Guardrails
- Only applies when all six facts are explicitly true.
- Does not override higher-priority conditions d, e, or f if they are true.
- Requires explicit confirmation that no other conditions have been met.

## Output
Hotel selection result based on HT-ht07-h09's conditions, with Qinglan Hotel as the fallback via shared default-hotel-selection when conditions a, b, c are false.
