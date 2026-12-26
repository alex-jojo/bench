# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box using conditional rules tied to order attributes like gift wrapping and customer status.

## Possible Strategies
1. **Evaluate attributes**: Check `gift_wrap`, `member`, and other order attributes.
2. **Conditional inclusion**:
   - Pack `e` (Decorative ribbon) and `d` (Tasting sample) if `gift_wrap`=true.
   - Pack `a` (Tea) and `b` (Cookies) if `member`=true.
3. **Avoid extras**: Ensure no unneeded items are added.
4. **Seal** the box only after confirming exact item counts match required rules.

## Retrieved Lessons
- **Gift wrapping rules**: When `gift_wrap`=true, include `d` (Tasting sample) and `e` (Decorative ribbon) as observed in historical records (R12, R16).
- **Member-specific rules**: When `member`=true, include `a` (Tea) and `b` (Cookies) as inferred from R02 and R12.
- **Fixed policy**: Follow the store's fixed packing policy, which ties items to at most two attributes.

## Execution Checklist
- **Check attributes**: Confirm `gift_wrap`=true and `member`=true.
- **Pack required items**:
  - `pack("d")` for Tasting sample (gift_wrap=true)
  - `pack("e")` for Decorative ribbon (gift_wrap=true)
  - `pack("a")` for Tea (member=true)
  - `pack("b")` for Cookies (member=true)
- **Seal the box**: Call `seal()` after confirming exactly these four items are present.

## Cautions
- **Avoid overpacking**: Do not include items like `c` (Birthday card) or `f` (Padding) unless explicitly required by attributes.
- **Reserve final call**: Ensure one call remains for sealing.
- **No untested combinations**: Stick to rules validated in historical records (e.g., R12, R16).

Current observations and environment feedback always override this skill.