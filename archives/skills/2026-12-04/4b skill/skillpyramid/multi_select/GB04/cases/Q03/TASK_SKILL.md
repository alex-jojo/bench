# Attribute-Based Gift Packing for Member with First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for an order with birthday=true, first_order=true, member=true. The box must contain only the required items and no extras.

## Possible Strategies
1. **Evaluate attributes**:
   - `birthday=true` → include `c` (Birthday card)
   - `first_order=true` → include `a` (Tea), `b` (Cookies), `y` (Coaster)
   - `member=true` → no explicit requirement in this profile (x is excluded based on evidence)
2. **Pack required items** one at a time.
3. **Seal** only after confirming exactly one unit of each required item is present.

## Retrieved Lessons
- **attribute-driven-gift-box-packing-pattern**: Confirms `birthday` → `c`, `first_order` → `a`, `b`, `y`.
- **multi-select-gb04-r19**: Rules out `x` (Brand sticker) in this profile due to untested conditions.
- **attribute-driven-gift-box-packing**: Ensures items are required based on up to two attributes.

## Execution Checklist
1. **Check attributes**:
   - Confirm `birthday=true` → pack `c`.
   - Confirm `first_order=true` → pack `a`, `b`, `y`.
   - Confirm `member=true` → do not pack `x` (evidence from R19 rules it out).
2. **Pack items**:
   - Call `pack("a")` (Tea)
   - Call `pack("b")` (Cookies)
   - Call `pack("c")` (Birthday card)
   - Call `pack("y")` (Coaster)
3. **Verify box**:
   - Ensure box contains exactly one unit of `a`, `b`, `c`, `y`.
   - No other items (e.g., `x`, `d`, `e`, `f`) are present.
4. **Seal**:
   - Call `seal()` only when the box meets the exact requirements.

## Cautions
- **Avoid overpacking**: Do not include `x` (Brand sticker) or other items not explicitly required by attributes.
- **Attribute dependencies**: `member=true` does not independently require items in this profile.
- **Sealing constraints**: Sealing is only allowed when the box contains exactly one unit of each required item and no extras.
- **Environment feedback**: Current observations override this skill; adjust based on real-time results.