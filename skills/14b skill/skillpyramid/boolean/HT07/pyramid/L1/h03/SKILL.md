---
name: HT-ht07-h03
description: |
  Provisional Skill for Instance H03 with Default Hotel Reference
---

# Provisional Skill for Instance H03

## Purpose
Determine the correct hotel selection for a scenario where the lead guest arrives before 22:00, takes a train, and has visited the city before, with a meeting starting before 09:00 but a stay of only two nights.

## When to Use
This skill applies when the lead guest arrives before 22:00 (d = false), takes a train (b = true), has visited before (e = false), has an early meeting (a = true), and a stay of less than three nights (c = false).

## Inputs / Expected Context
- Lead guest arrives before 22:00 (d = false)
- Lead guest takes a train (b = true)
- Lead guest has visited the city before (e = false)
- Meeting starts before 09:00 (a = true)
- Stay duration is less than three nights (c = false)

## Workflow
1. Verify the lead guest arrives before 22:00 (d = false) and has an early meeting (a = true).
2. Confirm the lead guest takes a train (b = true) and has visited the city before (e = false).
3. Check if the stay duration is less than three nights (c = false).
4. If none of the specific conditions (a-f) are met, [reuse skill: default-qinglan-hotel-selection | when: all conditions false | provides: default hotel selection].
5. Apply the key rule: If d = false and a = true, Hechuan Hotel is not the correct choice. Re-evaluate based on other conditions or default selection.

## Verification
- Ensure that Hechuan Hotel is ruled out when d = false and a = true.
- Confirm the correct hotel aligns with historical data or other triggered conditions (e.g., b = true or e = false).
- Validate that the default hotel selection is used only when all conditions (a-f) are false.

## Constraints / Guardrails
- This skill does not override explicit condition-based rules (e.g., condition a).
- The default hotel selection is only a fallback when no other conditions apply.

## Output
Correct hotel selection based on evaluated conditions, with fallback to Qinglan Hotel if all conditions (a-f) are false.
