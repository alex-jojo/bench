# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the order's conditions and historical feedback.

## Possible Strategies
Evaluate the three ordered conditions (a-f) in sequence. Use the first true condition to determine the promotion. If all conditions are false, apply the default "No promotion". The conditions and default map to the four options: "Double points", "CNY 20 off", "Free shipping", and "No promotion".

## Retrieved Lessons
- **OD-od05-h15**: Subtotal ≥200 (d) and Saturday (f) are critical conditions. If "CNY 20 off" is ruled out, the correct promotion is likely "Free shipping" or "Double points".
- **OD-od05-h02**: First-time orders (a) can trigger promotions, but this order has prior orders (a is false).
- **OD-od05-h20**: App usage (c) and Saturday (f) influence promotion selection. Since the order was placed via the website (c is false), focus on d (subtotal) and f (Saturday).
- **OD-od05-h14**: Store-brand items (e) and subtotal (d) are competing conditions. This order has third-party brands (e is false), so d is the key.

## Execution Checklist
1. **Check condition d (subtotal ≥200)**: The order subtotal is 218 CNY (true).
2. **Check condition f (Saturday)**: The order was placed on Saturday (true).
3. **Check condition a (first-time order)**: The customer has 2 prior orders (false).
4. **Determine priority**: Since "CNY 20 off" was ruled out, the first true condition (d) maps to "Free shipping" if d is prioritized. If f is prioritized, "Free shipping" or "No promotion" applies.
5. **Final Decision**: Based on the feedback ruling out "CNY 20 off" and the priority of d and f, the correct promotion is **"Free shipping"**.

## Cautions
- Ambiguity in condition order: Ensure d (subtotal) is evaluated before f (Saturday) if d is the intended trigger.
- Default fallback: If all conditions are false, "No promotion" applies, but this case has true conditions.
- Feedback validation: "CNY 20 off" is invalid, so focus on d and f for the correct label.