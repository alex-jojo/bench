# Promotion Evaluation Based on Sequential Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three conditions in sequence to determine the applicable promotion, defaulting to "No promotion" if none are met.

## Possible Strategies
1. Check if the order meets the first condition (e.g., a AND c). If true, apply the corresponding promotion.
2. If the first condition is false, check the second condition (e.g., b AND d). If true, apply the corresponding promotion.
3. If the second condition is false, check the third condition (e.g., d AND e AND f). If true, apply the corresponding promotion.
4. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **OD-od10-h03**: If membership status is "Member" (b) and subtotal ≥ 200 (d), apply "CNY 20 off".
- **OD-od10-h16**: If subtotal ≥ 200 (d), store-brand item (e), and order on Saturday (f), apply "CNY 20 off".
- **PROMOTION-EVALUATION-SEQUENTIAL-CONDITIONS**: Conditions must use distinct facts, evaluated in sequence, with a default of "No promotion".

## Execution Checklist
- **Check Condition 1**: a (first order) AND c (app). If true, apply "Double points".
- **Check Condition 2**: b (membership) AND d (subtotal ≥ 200). If true, apply "CNY 20 off".
- **Check Condition 3**: d (subtotal ≥ 200) AND e (store-brand item) AND f (Saturday). If true, apply "CNY 20 off".
- **Default**: If all conditions are false, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in order. Verify that each condition uses distinct facts as per the task structure.
- The order of conditions is critical. For example, if the third condition (d, e, f) is true, it overrides earlier conditions.
- The default applies only when none of the three conditions are met.