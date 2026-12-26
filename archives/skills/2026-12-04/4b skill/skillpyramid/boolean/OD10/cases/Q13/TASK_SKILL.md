# Promotion Selection Based on Order Facts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order by evaluating three sequential conditions based on order attributes, defaulting to "No promotion" if none are met.

## Possible Strategies
Evaluate three conditions in order, each using distinct customer facts. If any condition is met, apply the corresponding promotion. If none are met, apply the default "No promotion".

## Retrieved Lessons
- **PROMOTION-EVALUATION-SEQUENTIAL-CONDITIONS**: Conditions use distinct facts (a, b, c, d, e, f) and are evaluated in sequence.
- **OD-od10-h01**: If an order meets a (first order), c (app), d (subtotal ≥ 200), and e (store-brand item), but f (weekend) or b (membership) are false, the promotion is "No promotion".
- **OD-od10-h16**: If an order includes a store-brand item (e), has a subtotal ≥ CNY 200 (d), and is placed on Saturday (f), the promotion is "CNY 20 off".

## Execution Checklist
1. **Check Condition 1**: Is the order a first order (a) and placed through the app (c)?  
   - If **true**, apply "Double points" (as per condition 1 logic).  
   - If **false**, proceed to Condition 2.

2. **Check Condition 2**: Is the customer a member (b) and the subtotal ≥ CNY 200 (d)?  
   - If **true**, apply "CNY 20 off" (as per condition 2 logic).  
   - If **false**, proceed to Condition 3.

3. **Check Condition 3**: Does the order include a store-brand item (e) and was placed on Saturday (f)?  
   - If **true**, apply "CNY 20 off" (as per condition 3 logic).  
   - If **false**, apply "No promotion".

## Cautions
- **Order of Evaluation**: Conditions must be checked in sequence. Earlier conditions override later ones if met.
- **Fact Usage**: Ensure each condition uses unique facts (a, b, c, d, e, f) exactly once.
- **Default Rule**: "No promotion" applies only if all three conditions are false.
- **Current Facts**: In the given order, a (first order) is false (prior orders = 2), b (membership) is false (Regular customer), c (app) is false (Website), d (subtotal) is false (86 CNY), e (store-brand) is false (Third-party brands), and f (weekend) is false (Wednesday). Thus, all conditions are false, and the default "No promotion" applies.

Current observations and environment feedback always override this skill.