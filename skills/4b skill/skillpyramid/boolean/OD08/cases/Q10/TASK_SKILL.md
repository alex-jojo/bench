# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate order conditions to select the appropriate promotion: "Double points", "CNY 20 off", "Free shipping", or "No promotion".

## Possible Strategies
1. Check if the order meets any of the three priority conditions in sequence:
   - Condition 1: Store-brand item (e) is true → "Double points"
   - Condition 2: Member (b) and subtotal ≥ CNY 200 (d) → "Double points"
   - Condition 3: First order (a) and app (c) → "Double points"
2. If none of the conditions are met, apply "No promotion".

## Retrieved Lessons
- "apply-double-points-based-on-conditions" prioritizes conditions involving store-brand item (e), member+subtotal (b+d), and first-order+app (a+c).
- "OD-od08-h19" specifies "Free shipping" when both store-brand item (e) and Saturday/Sunday (f) are true, but this is secondary to "Double points" checks.

## Execution Checklist
1. **Check Condition 1**: Is the order includes a store-brand item (e)?  
   - If true → Apply "Double points".
2. **Else, Check Condition 2**: Is the customer a member (b) and has a subtotal ≥ CNY 200 (d)?  
   - If true → Apply "Double points".
3. **Else, Check Condition 3**: Is the order a first order (a) and placed via app (c)?  
   - If true → Apply "Double points".
4. **Else**: Apply "No promotion".

## Cautions
- Ensure all six facts (a-f) are evaluated exactly once across conditions.
- Prioritize "Double points" over "Free shipping" unless conditions explicitly override.
- Environment feedback always overrides this skill.