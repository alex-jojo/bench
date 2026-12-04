---
name: HT-ht08-h11
description: |
  **Provisional Skill for This Instance:**
---

If the stay includes **three consecutive nights** (c) **and** the **hotel arrival is at or after 22:00 on the check-in date** (d), choose **Hechuan Hotel**. This is supported by trajectory **H11**, where these conditions were met and the correct label was "Hechuan Hotel." 

**Unresolved Alternatives:**  
- The role of **b** (train travel) and **e** (first visit) in other conditions remains untested in this case.  
- The default option (**Qinglan Hotel**) and other conditions (e.g., involving **a** or **f**) are not evaluated here due to the early trigger of the first condition.  

# Hotel Selection - Hechuan Hotel (HT-ht08-h11)

## Purpose
Select **Hechuan Hotel** if the booking includes **three consecutive nights** (c) **and** the **hotel arrival is at or after 22:00 on the check-in date** (d).

## When to Use
When evaluating conditions **c** and **d** in the hotel selection process.

## Inputs / Expected Context
- Check-in and check-out dates
- Hotel arrival time
- Booking confirmation details

## Workflow
1. [reuse skill: atomic-condition-check | when: evaluate condition c | provides: verify three-night stay]
   - Input: condition identifier "c", booking duration data
2. [reuse skill: atomic-condition-check | when: evaluate condition d | provides: verify late arrival]
   - Input: condition identifier "d", arrival time and check-in date
3. If both checks return **true**, select **Hechuan Hotel**.
4. If either check returns **false**, proceed to evaluate other conditions in order.

## Verification
- Confirm the three-night stay and late arrival conditions via atomic-condition-check.
- Ensure no prior conditions (a, b, e, f) override this selection.

## Constraints / Guardrails
- This condition is evaluated **before** other conditions.
- Delegates to **atomic-condition-check** for condition evaluation.
- Does not consider **a** (early meeting), **b** (train travel), **e** (first visit), or **f** (group size) unless the initial condition fails.

## Output
Label "Hechuan Hotel" if conditions **c** and **d** are both met.
