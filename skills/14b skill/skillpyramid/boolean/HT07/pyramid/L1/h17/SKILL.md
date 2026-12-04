---
name: HT-ht07-h17
description: |
  **Skill:**
---

Select **Hechuan Hotel** for lead guests on their first visit (e) arriving after 22:00 (d), with fallback to shared default hotel selection when conditions a, b, and c are all false.  

# Hotel Selection for First Visit with Late Arrival

## Purpose
Select Hechuan Hotel for lead guests on their first visit arriving after 22:00, with a fallback to the shared default hotel selection rule when conditions a, b, and c are false.

## When to Use
Triggered when:
- Condition **d** (arrival after 22:00) is true
- Condition **e** (first visit) is true
- If neither applies, evaluate the fallback rule for conditions a, b, c

## Inputs / Expected Context
- Evaluation status of conditions d (arrival after 22:00), e (first visit), and a, b, c (early meeting, train arrival, three-night stay)
- No higher-priority conditions (d, e) have been evaluated as true
- Hotel selection process has reached the fallback stage

## Workflow
1. Confirm that conditions **d** (arrival after 22:00) and **e** (first visit) are both true
2. Select **Hechuan Hotel** as the default option under these conditions
3. If conditions **d** and **e** are not both true, check if conditions **a**, **b**, and **c** are all false
4. If **a**, **b**, and **c** are all false, [reuse skill: default-hotel-selection | when: a, b, c are false | provides: default Qinglan Hotel selection]
5. If other conditions (e.g., a + b) are evaluated, they may override this selection, but this example does not confirm or rule them out.

## Verification
- Confirm conditions **d** and **e** are both true for Hechuan Hotel selection
- Verify that conditions **a**, **b**, and **c** are explicitly false before applying the shared default hotel selection rule
- Ensure no higher-priority conditions (d, e) have been met before falling back

## Constraints / Guardrails
- Only applies to lead guests on their first visit (e) with late arrivals (d)
- Falls back to the shared default hotel selection rule when **a**, **b**, and **c** are false
- Does not override conditions **d** or **e** if they are true

## Output
- **Hechuan Hotel** when **d** and **e** are true
- **Qinglan Hotel** when **a**, **b**, and **c** are false and **d**/**e** are unmet
