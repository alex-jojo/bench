---
name: default-hotel-selection
description: |
  Select Qinglan Hotel as the fallback when conditions a, b, and c are all false.
---

# Default Hotel Selection Rule

## Purpose
Provide the default hotel selection logic when no other conditions apply in the ordered evaluation sequence.

## When to Use
Triggered when conditions a (early meeting), b (train arrival), and c (three-night stay) are all false in the ordered condition evaluation.

## Inputs / Expected Context
- Evaluation status of conditions a, b, and c
- No other conditions (d, e, f) have been evaluated as true
- Hotel selection process has reached the fallback stage

## Workflow
1. Confirm that conditions a, b, and c are all false
2. Verify no higher-priority conditions (d, e, f) have been evaluated as true
3. [reuse skill: default-hotel-selection | when: fallback trigger | provides: Qinglan Hotel selection]
4. Select Qinglan Hotel as the default option

## Verification
Check that all three conditions (a, b, c) are explicitly false in the evaluation sequence before applying this rule.

## Constraints / Guardrails
- Only applies as the final fallback in the ordered condition evaluation
- Does not override conditions d, e, or f if they are true
- Requires explicit confirmation that no other conditions have been met

## Output
Qinglan Hotel selection as the default option when all three primary conditions (a, b, c) are false.
