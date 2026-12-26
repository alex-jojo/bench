---
name: HT-ht10-h19
description: |
  Evaluates condition **d** (arrival ≥22:00 on check-in date) to select **Yunbo Hotel**, with fallback logic for combined conditions (d + e) and default rules.
---

# HT-HT10-H19 - Hotel Selection with Condition D Priority

## Purpose  
Select the correct contract hotel by prioritizing condition **d** (arrival ≥22:00 on check-in date), which maps to **Yunbo Hotel**, while handling edge cases where **d** is true but other conditions (e.g., **e** or **f**) may influence the outcome.

## When to Use  
- When evaluating hotel selection for a business trip.  
- When **d** is explicitly true (arrival ≥22:00 on check-in date) but combined with **e** (first visit) or **f** (minimum two travelers).  

## Inputs / Expected Context  
- Trip itinerary with arrival time and check-in date.  
- Boolean values for conditions **d**, **e**, and **f**.  
- Full set of conditions (a-f) for fallback logic if **d** is false.  

## Workflow  
1. [reuse skill: single-condition-hotel-selector | when: condition d is true | provides: selects Yunbo Hotel]  
2. If the reuse skill returns **Yunbo Hotel**, confirm selection and apply override logic.  
3. If **d** is false but **e** (first visit) and **f** (minimum two travelers) are true, defer to the default hotel selection or additional rules.  
4. If **d** is false, proceed with the default hotel selection or evaluate other conditions (a, b, c, e, f) in order.  

## Verification  
- Confirm **d** is true (e.g., arrival at 22:30 on check-in date).  
- Validate **Yunbo Hotel** is selected via the reuse skill's output.  
- If **d** is true but **e** and **f** are also true, ensure Qinglan Hotel is not selected (per historical feedback).  

## Constraints / Guardrails  
- **d** takes precedence over other conditions when true.  
- This skill does not handle scenarios where multiple conditions (e.g., **d** + **e**) require nuanced overrides beyond **Yunbo Hotel**.  

## Output  
- **Yunbo Hotel** when **d** is true.  
- Fallback to default hotel selection or other conditions if **d** is false.
