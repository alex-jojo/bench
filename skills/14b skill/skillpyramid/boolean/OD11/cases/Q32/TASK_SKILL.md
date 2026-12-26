# Promotion Evaluation Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate order facts against structured conditions to select the correct promotion label from four options, following a strict evaluation order.

## Possible Strategies
1. Check if any of the three predefined conditions are met in sequence
2. Map the first true condition to its associated promotion
3. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- Free shipping applies when (c AND d) is true (OD-od11-h09)
- Conditions must be evaluated in fixed order (promotion-condition-evaluation)
- CNY 20 off applies when conditions are met via shared evaluation (OD-od11-h17)

## Execution Checklist
1. Verify order facts:
   - a: False (prior orders = 2)
   - b: False (Regular customer)
   - c: False (Website order)
   - d: True (CNY 218 subtotal)
   - e: False (Third-party brands)
   - f: True (Saturday order)

2. Evaluate conditions in sequence:
   - Condition 1: Check for store-brand item (e) → False
   - Condition 2: Check for (c AND d) → (False AND True) = False
   - Condition 3: Check for (e AND f) → (False AND True) = False

3. Apply default promotion since all conditions are false

## Cautions
- Strictly follow the predefined condition evaluation order
- Ensure all six facts are uniquely allocated across conditions
- Confirm default applies only when all conditions are false

Current observations and environment feedback always override this skill.