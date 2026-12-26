---
name: HT-ht06-h04
description: |
  **Skill:**
---

If the lead guest's final intercity leg into the city is by train (condition **b** is true), select **Yunbo Hotel**. This is supported by trajectory **H04**, where the lead guest took a high-speed train (b = true) but incorrectly selected **Songting Hotel**. The correct label for this case is **Yunbo Hotel**.  

**Unresolved Alternatives:**  
- No other conditions (a, c, d, e, f) are triggered in this instance, so the mapping for **b** is inferred from the feedback.  
- If all conditions (a, c, d, b, e, f) are false, use the default fallback mechanism.

# Hotel Selection Based on Intercity Train Travel

## Purpose
Select Yunbo Hotel when the lead guest's final intercity leg is by train (condition b = true), or fall back to Qinglan Hotel when all conditions are false.

## When to Use
When the lead guest's final intercity leg is by train (b = true) and no other conditions are triggered, or when all evaluation conditions (a, c, d, b, e, f) are false.

## Inputs / Expected Context
- Evaluation of condition **b** (intercity train travel)
- Determination that conditions **a, c, d, e, f** are all false (if applicable)

## Workflow
1. Confirm if the lead guest's final intercity leg is by train (condition **b** = true).
2. If **b** is true, select **Yunbo Hotel**.
3. If **b** is false, check if conditions **a, c, d, e, f** are all false.
4. If all conditions are false, [reuse skill: default-hotel-selection-when-all-conditions-false | when: all conditions false | provides: default Qinglan Hotel selection].

## Verification
- Confirm condition **b** is true for Yunbo Hotel selection.
- If using the fallback, verify all six conditions (a, c, d, b, e, f) are explicitly false and no other rules were triggered.

## Constraints / Guardrails
- Only applicable when condition **b** is true or all other conditions are false.
- Cannot override explicit condition matches from earlier in the evaluation sequence.

## Output
Yunbo Hotel (if b = true) or Qinglan Hotel (if all conditions are false)
