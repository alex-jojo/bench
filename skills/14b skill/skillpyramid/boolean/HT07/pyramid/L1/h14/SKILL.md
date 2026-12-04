---
name: HT-ht07-h14
description: |
  **Skill:**
---

If the lead guest arrives at or after 22:00 on the scheduled check-in date (condition `d`), select **Hechuan Hotel**. If `d` is false and conditions `a`, `b`, and `c` are all false, fall back to the default hotel selection via reuse.

# Hotel Selection for Late Arrival (Condition d)

## Purpose
Select Hechuan Hotel when the lead guest arrives at or after 22:00 on the check-in date. Fall back to the default hotel selection when no conditions apply.

## When to Use
Triggered when:
- Condition `d` (arrival at or after 22:00) is true, or
- Conditions `a`, `b`, and `c` are all false (default fallback)

## Inputs / Expected Context
- Evaluation status of conditions `a`, `b`, `c`, and `d`
- Local arrival time on the check-in date
- Hotel selection process has reached this rule

## Workflow
1. Confirm that condition `d` (arrival at or after 22:00) is true
2. If true, select **Hechuan Hotel**
3. If `d` is false, check if conditions `a`, `b`, and `c` are all false
4. If `a`, `b`, and `c` are all false, [reuse skill: default-hotel-selection | when: a, b, c all false | provides: default hotel selection]

## Verification
- For step 2: Confirm arrival time meets 22:00+ cutoff
- For step 4: Verify all three conditions `a`, `b`, and `c` are explicitly false

## Constraints / Guardrails
- Only applies when `d` is false and no higher-priority conditions (e.g., `e`, `f`) have been evaluated
- Does not override conditions `e` or `f` if they are true
- Requires explicit confirmation of `a`, `b`, and `c` falsity before defaulting

## Output
- **Hechuan Hotel** if `d` is true
- **Qinglan Hotel** (via reuse) if `d` is false and `a`, `b`, `c` are all false
