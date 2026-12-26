# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion by evaluating three ordered conditions and a default, using the first true condition's mapped label.

## Possible Strategies
1. Evaluate conditions in sequence: 
   - First, check if the order was placed via the app (c = true) or has a subtotal ≥ CNY 200 (d = true).
   - If neither, check if the order includes a store-brand item (e = true) and was placed on a weekend (f = true).
   - If all conditions are false, default to "No promotion".
2. Map the first true condition to its corresponding promotion label based on historical patterns:
   - "Double points" is often linked to first-time orders (a = true) or app usage (c = true).
   - "CNY 20 off" is associated with store-brand items (e = true) or subtotal ≥ CNY 200 (d = true).
   - "Free shipping" is tied to subtotal ≥ CNY 200 (d = true) or weekend orders (f = true).

## Retrieved Lessons
- **OD-od05-h20**: Conditions likely prioritize app (c), subtotal (d), and weekend (f) in sequence. If app (c) is true, the promotion may be "Free shipping" or "CNY 20 off".
- **OD-od05-h14**: Store-brand items (e) may override earlier conditions if true, but feedback rules out "Double points" in some cases.
- **OD-od05-h12**: App usage (c) and first-time orders (a) trigger "Double points", but this instance has prior orders (a = false).

## Execution Checklist
1. **Check app usage (c)**: The order was placed via the app (c = true).  
   - If true, evaluate if "Double points" or "Free shipping" applies based on historical patterns.
2. **Check subtotal (d)**: The subtotal is ≥ CNY 200 (d = true).  
   - If true, "Free shipping" or "CNY 20 off" may apply, depending on condition priority.
3. **Check store-brand item (e)**: The order includes a store-brand item (e = true).  
   - If true, "CNY 20 off" may apply if conditions prioritize store-brand items.
4. **Default to "No promotion"**: If all conditions are false, select "No promotion".

## Cautions
- Feedback only rules out submitted labels, not confirms others. "No promotion" was ruled out, so the correct promotion is among the other three.
- Condition-to-label mapping is not explicitly defined, so prioritize historical patterns and condition order.
- Weekend orders (f) and store-brand items (e) may interact with subtotal (d) in ambiguous ways; ensure the first true condition is prioritized.