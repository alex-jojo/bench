# Promotion Chooser Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on sequential condition checks using order facts.

## Possible Strategies
Evaluate conditions in order: first check if the order includes a store-brand item (e), then verify app placement (c) and subtotal ≥ CNY 200 (d), and finally check membership status (b) and subtotal ≥ CNY 200 (d). Use "CNY 20 off" for store-brand items when e is the first true condition, "Double points" for app orders with sufficient subtotal, and "No promotion" as default.

## Retrieved Lessons
- Use condition-evaluation-sequence for store-brand items (e) with priority for "CNY 20 off"
- Apply "Double points" for app orders (c) with store-brand item (e) when both are true
- Default to "No promotion" if all conditions fail

## Execution Checklist
1. Check if order includes store-brand item (e): true
2. Verify app placement (c): false
3. Confirm subtotal ≥ CNY 200 (d): true
4. Check membership status (b): false
5. Evaluate conditions in order: e is true → apply "CNY 20 off"

## Cautions
- Conditions must be evaluated in exact order
- Ensure correct interpretation of order facts
- Feedback about incorrect labels must be respected
- "CNY 20 off" applies only when e is the first true condition
Current observations and environment feedback always override this skill.