---
name: HT-ht11-h04
description: |
  Selects Hechuan Hotel when condition `a` (early morning meeting) is true, following the standardized condition evaluation sequence
---

# Hechuan Hotel Selection Rule

## Purpose
Selects Hechuan Hotel when a meeting starts strictly before 09:00 on the day after check-in, following the standardized condition evaluation sequence.

## When to Use
When evaluating hotel options for a trip where condition `a` (meeting before 09:00) is true, and the strict condition evaluation order applies.

## Inputs / Expected Context
- Trip itinerary with conditions a, b, c, d, e, f
- Hotel selection criteria based on condition evaluation
- Reuse of condition evaluation order logic

## Workflow
1. [reuse skill: condition-evaluation-order | when: condition check | provides: ordered condition verification]
2. If condition `a` is true, select **Hechuan Hotel** as the required option
3. If `a` is false, follow the shared evaluation sequence for other conditions

## Verification
Confirm that Hechuan Hotel is selected only when condition `a` is true and the evaluation order is strictly followed.

## Constraints / Guardrails
- Must use the shared condition evaluation order
- Only applies when `a` is true
- Cannot override the evaluation sequence or default selection logic

## Output
The hotel selected based on the first true condition in the evaluation sequence, with Hechuan Hotel as the specific outcome for condition `a`
