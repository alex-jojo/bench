# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies promotion rules based on order facts by reusing shared condition evaluation logic for subtotal (d), store-brand (e), and weekend (f) checks while incorporating task-specific context.

## Possible Strategies
1. Check if merchandise subtotal meets CNY 200 threshold (d)
2. Verify presence of store-brand item (e)
3. Confirm order placement on weekend (f)
4. Use "No promotion" as default if all conditions fail

## Retrieved Lessons
- The promotion selection follows a strict evaluation order: subtotal (d) → store-brand (e) → weekend (f)
- "Double points" is prioritized for store-brand items (e) or first-time app orders (a and c)
- "CNY 20 off" applies when subtotal meets threshold (d)
- "Free shipping" applies for weekend orders (f)
- Membership status (b) and first-order status (a) influence promotion logic but are evaluated through shared condition checks

## Execution Checklist
- Check if merchandise subtotal is ≥ CNY 200 (fact d). If true, apply "CNY 20 off"
- If d is false, check if order includes store-brand item (fact e). If true, apply "Double points"
- If e is false, check if order was placed on weekend (fact f). If true, apply "Free shipping"
- If all conditions are false, apply default "No promotion"

## Cautions
- Always evaluate conditions in the specified order (d → e → f)
- Membership status (b) and first-order status (a) are considered through shared condition checks
- The order channel (fact c) affects promotion logic for first-time users
- Ensure the evaluation sequence matches the specified condition order

Current observations and environment feedback always override this skill.