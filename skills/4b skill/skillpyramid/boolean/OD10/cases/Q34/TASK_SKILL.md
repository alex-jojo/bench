# Promotion Selection Order Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on order conditions evaluated in sequence.

## Possible Strategies
Evaluate the three conditions in order. If any condition is true, apply its promotion. Otherwise, use the default.

## Retrieved Lessons
- If membership status is "Member" (b) and merchandise subtotal ≥ CNY 200 (d), apply "CNY 20 off".
- If the order includes a store-brand item (e) and is placed on Saturday (f), apply "CNY 20 off".
- If none of the three conditions are met, apply "No promotion".

## Execution Checklist
1. Check if the order is a first order (a): False (prior orders = 2).
2. Check if membership status is "Member" (b) and merchandise subtotal ≥ CNY 200 (d): True (b = true, d = true). Apply "CNY 20 off".
3. Check if the order includes a store-brand item (e) and is placed on Saturday (f): False (e = false, f = false).

## Cautions
- Ensure conditions are evaluated in the correct order.
- Verify that all six facts are used exactly once across the three conditions.
- Current observations and environment feedback always override this skill.