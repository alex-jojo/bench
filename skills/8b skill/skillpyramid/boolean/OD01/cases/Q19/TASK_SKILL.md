# Promotion Apply Order Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies promotion rules based on order facts by reusing shared condition evaluation logic for subtotal (d), store-brand (e), and weekend (f) checks while incorporating task-specific context.

## Possible Strategies
1. Check if the order meets the conditions for "Double points" (a, c, d) using the shared evaluation logic.
2. If not, evaluate conditions in the order of subtotal (d), store-brand (e), and weekend (f) as defined by the shared skill.
3. Apply the first true condition or default to "No promotion".

## Retrieved Lessons
- **od-od01-h10**: First order via app with ≥CNY 200 subtotal triggers "Double points".
- **evaluate-promotion-conditions**: Sequential condition evaluation framework (d → e → f).
- **od-od01-h07**: Member with zero prior orders uses shared condition logic.

## Execution Checklist
1. **Check for "Double points" priority**: 
   - Confirm **a** (first order), **c** (app), and **d** (subtotal ≥200) are true.
   - If all true, apply "Double points".
2. **Evaluate sequential conditions**:
   - **Check d** (subtotal ≥200): If true, apply "CNY 20 off".
   - **Else check e** (store-brand): If true, apply "Double points".
   - **Else check f** (weekend): If true, apply "Free shipping".
   - **Else default to "No promotion"**.

## Cautions
- Ensure conditions are evaluated in the exact order (d → e → f) unless overridden by priority rules.
- Product brand status (e) only matters if subtotal condition (d) is met.
- Verify that "Double points" priority (a, c, d) is applied before sequential evaluation.