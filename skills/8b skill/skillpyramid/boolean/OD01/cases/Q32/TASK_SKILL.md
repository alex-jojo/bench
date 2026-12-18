# Promotion Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct promotion based on the first true condition among three ordered facts (d, e, f) or the default if all are false.

## Possible Strategies
1. Check if the merchandise subtotal (d) is ≥ CNY 200.
2. If false, check if the order includes a store-brand item (e).
3. If false, check if the order was placed on a weekend (f).
4. If all are false, apply the default "No promotion".

## Retrieved Lessons
- **evaluate-promotion-conditions**: Sequentially evaluate d → e → f for promotions.
- **od-od01-h09**: Use shared logic for d, e, f with "No promotion" as default.
- **od-od01-h03**: Prioritize first-order checks (a) before d/e/f, but this instance has prior orders.

## Execution Checklist
- **Check d**: Merchandise subtotal is CNY 218 ≥ 200 → **True**.
- **Apply "CNY 20 off"** as the first true condition.
- **Skip e and f** since d is already true.
- **Default not needed** as d is true.

## Cautions
- Conditions must be evaluated in exact order (d → e → f).
- "No promotion" only applies if all conditions are false.
- Membership status (b) and app placement (c) are irrelevant here due to the condition sequence.