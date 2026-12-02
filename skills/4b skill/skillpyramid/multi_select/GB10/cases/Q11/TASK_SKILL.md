# Gift Packing Based on Current Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (member, courier, gift_wrap) and seal the box when complete.

## Possible Strategies
1. **Evaluate order attributes** to determine required items:
   - Always required: a (Tea), b (Cookies)
   - Conditional requirements:
     - d (Tasting sample) if courier is true
     - e (Decorative ribbon) if gift_wrap is true
     - f (Extra cushioning pad) if gift_wrap is true
     - x (Brand sticker) if member is true
2. **Pack one unit of each required item**.
3. **Seal the box** only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Always required items**: a (Tea), b (Cookies) based on general policy.
- **Conditional requirements**: d (courier), e/f (gift_wrap), x (member) based on attribute checks.
- **Avoid unneeded items**: y (Coaster) is not required here as first_order is false.

## Execution Checklist
1. **Check attributes**:
   - courier: true → pack d (Tasting sample)
   - gift_wrap: true → pack e (Ribbon), f (Cushioning pad)
   - member: true → pack x (Brand sticker)
2. **Pack items**:
   - `pack(a)`
   - `pack(b)`
   - `pack(d)`
   - `pack(e)`
   - `pack(f)`
   - `pack(x)`
3. **Seal the box**:
   - Confirm box contains exactly one unit of each required item (a, b, d, e, f, x).
   - Call `seal()` only after verification.

## Cautions
- **Zero points for unneeded items**: Adding y (Coaster) or other unrequired items results in 0 points.
- **Sealing only when complete**: Seal only after all required items are packed once.
- **Attribute dependencies**: Member status and courier delivery directly influence item selection.
- **Policy compliance**: Items are required based on at most two attributes; avoid overpacking.