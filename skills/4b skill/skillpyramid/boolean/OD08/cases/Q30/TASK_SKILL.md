# Determine Promotion Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion (Double points, CNY 20 off, Free shipping, or No promotion) based on the order's attributes evaluated in sequence.

## Possible Strategies
1. Check if the order includes a store-brand item (e). If true, apply "Double points".
2. Else, check if the customer is a member (b) and the subtotal is ≥ CNY 200 (d). If true, apply "Double points".
3. Else, check if the order is the first (a) and placed via the app (c). If true, apply "Double points".
4. Else, apply "No promotion".

## Retrieved Lessons
- **apply-double-points-based-on-conditions**: Validates the priority order of conditions (e → b+d → a+c) and ensures all six facts are used exactly once.
- **OD-od08-h19**: Confirms "Double points" takes precedence over "Free shipping" when overlapping conditions are met.
- **OD-od08-h12**: Highlights that "Free shipping" is only applied if no other promotions are valid and the order is on Saturday.
- **OD-od08-h18**: Notes that "CNY 20 off" is applied only when Saturday condition is met and other promotions fail.

## Execution Checklist
- **Check condition e (store-brand item)**: True in this case (product_brands = "Includes a store-brand item").
- **Apply "Double points"** immediately, as the first condition is met.
- **Skip subsequent conditions** (b+d, a+c) since the first true condition has already been identified.
- **Ensure all six facts** (a, b, c, d, e, f) are used exactly once across conditions.

## Cautions
- Conditions must be evaluated in strict order (e → b+d → a+c). Do not bypass earlier conditions.
- "Double points" takes precedence over "Free shipping" or "CNY 20 off" when overlapping conditions are met.
- If the order is placed on Saturday (f), "Free shipping" or "CNY 20 off" may apply only if earlier conditions (e, b+d, a+c) are false.
- Current observations and environment feedback always override this skill.