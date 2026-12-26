---
name: HT-ht09-h07
description: |
  Select Yunbo Hotel when condition **a** (early morning meeting) is true
---

# Select Hotel Based on Condition a

## Purpose
Delegate hotel selection to the shared condition evaluation system, with a specific mapping for condition **a** to Yunbo Hotel.

## When to Use
When condition **a** is true (meeting starts before 09:00 on the morning after check-in) and no higher-priority condition has been triggered.

## Inputs / Expected Context
- Business trip itinerary with all six conditions (a-f) evaluated
- [reuse skill: evaluate-conditions-select-hotel | when: condition evaluation | provides: hotel selection based on first true condition]

## Workflow
1. Use the shared condition evaluation system to check all conditions in order (a → b → c → d → e → f)
2. If condition **a** is the first true condition encountered, select **Yunbo Hotel**
3. If a higher-priority condition (b, c, d, e, or f) is true first, follow its corresponding hotel mapping
4. If no conditions are true, use the default hotel

## Verification
- Confirm that condition **a** was evaluated before other conditions
- Verify that Yunbo Hotel was selected when condition **a** was true and no higher-priority conditions were met
- Ensure the shared evaluation system was used for condition checking

## Constraints / Guardrails
- Condition evaluation order must follow the task structure exactly
- This skill only defines the hotel mapping for condition **a**
- Higher-priority conditions take precedence over this rule

## Output
Yunbo Hotel when condition **a** is the first true condition, or the hotel mapped to the first true condition in the evaluation sequence
