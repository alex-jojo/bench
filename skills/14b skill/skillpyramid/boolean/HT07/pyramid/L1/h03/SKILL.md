---
name: HT-ht07-h03
description: |
  **Provisional Skill for Instance H03 with Default Fallback**
---

# Provisional Hotel Selection for Instance H03

## Purpose
Determine the correct hotel selection for instance H03, with a fallback to Qinglan Hotel when conditions a, b, and c are all false.

## When to Use
Triggered when evaluating hotel selection for instance H03, particularly when conditions a (early meeting) and f (≥2 travelers) are true, or when conditions a, b, and c are all false.

## Inputs / Expected Context
- Evaluation status of conditions a, b, c, d, e, f
- Hotel selection process for instance H03
- Historical submission indicating Hechuan Hotel was incorrect

## Workflow
1. Confirm if **a** (early meeting) and **f** (≥2 travelers) are both true. If so, avoid **Hechuan Hotel**.
2. Check if conditions **a**, **b**, and **c** are all false. If true, [reuse skill: default-hotel-selection | when: conditions a, b, c are false | provides: Qinglan Hotel selection].
3. If **a** is true and **f** is true, proceed with hotel selection logic that excludes Hechuan Hotel.
4. Verify no higher-priority conditions (d, e, f) have been evaluated as true.

## Verification
- Confirm that **Hechuan Hotel** is not selected when **a** and **f** are true.
- Validate that the [reuse skill: default-hotel-selection] is applied only when conditions a, b, and c are all false.

## Constraints / Guardrails
- Only applies to instance H03.
- Avoids **Hechuan Hotel** when **a** and **f** are true.
- Default fallback to Qinglan Hotel is conditional on a, b, and c being false.

## Output
Correct hotel selection for instance H03, avoiding Hechuan Hotel when **a** and **f** are true, and using Qinglan Hotel as a fallback when conditions a, b, and c are all false.
