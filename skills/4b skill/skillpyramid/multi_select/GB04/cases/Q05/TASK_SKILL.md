# Gift Packing Based on Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the current order when gift wrapping is requested. The box must contain only the required items and no extras.

## Possible Strategies
- Identify items required by the `gift_wrap` attribute.
- Pack one unit of each required item.
- Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Gift wrap requires a, b, and e** (Tea, Cookies, Decorative ribbon) based on the `gift_wrap` attribute.
- **Courier status does not affect gift wrap requirements** in this scenario.
- **Birthday card (c)** is not required since `birthday` is false.
- **Extra cushioning pad (f)** is not required in this case, as per the policy.

## Execution Checklist
1. **Pack** item `a` (Tea) if `gift_wrap` is true.
2. **Pack** item `b` (Cookies) if `gift_wrap` is true.
3. **Pack** item `e` (Decorative ribbon) if `gift_wrap` is true.
4. **Seal** the box only when it contains exactly one unit of each required item (a, b, e) and no others.

## Cautions
- Do not pack extra items like `f`, `x`, or `y` unless explicitly required by the policy.
- Ensure the box contains only the required items and no duplicates.
- The sealing step must be reserved for the final step after all required items are packed.