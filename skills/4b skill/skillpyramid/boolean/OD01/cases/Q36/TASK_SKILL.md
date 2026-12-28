# Promotion Eligibility Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate order conditions to determine the applicable promotion based on first-order status, weekend placement, and subtotal thresholds.

## Possible Strategies
1. Check if the order is a first order (a). If true, apply "Double points".
2. If not, check if the order was placed on a weekend (f). If true, apply "Free shipping".
3. If not, check if the merchandise subtotal is at least CNY 200 (d). If true, apply "CNY 20 off".
4. If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od01-h17**: Prioritize subtotal ≥ CNY 200 for "CNY 20 off" if first-order conditions fail.
- **OD-od01-h08**: Apply "Double points" when membership status and store-brand item are true.
- **OD-od01-h02**: Apply "CNY 20 off" when store-brand item and weekend placement are true.

## Execution Checklist
- **Check a (First Order)**: If true, apply "Double points".
- **Check f (Weekend)**: If true, apply "Free shipping".
- **Check d (Subtotal ≥ CNY 200)**: If true, apply "CNY 20 off".
- **Default**: Apply "No promotion".

## Cautions
- Condition order is critical; facts must be used exactly once across conditions.
- Ensure all facts (a, f, d) are evaluated in sequence.
- If first-order conditions (a and c) are true, "Double points" takes precedence over other promotions.
- Verify that the order context includes all required facts (a, f, d).

Current observations and environment feedback always override this skill.