# Gift Box Packing for Courier and Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a courier delivery order with gift wrap. The packing policy is determined by the order attributes: `courier` is true, `gift_wrap` is true, and other attributes (`birthday`, `member`, `first_order`) are false.

## Possible Strategies
1. Identify required items based on `courier` and `gift_wrap` attributes.
2. Pack exactly one unit of each required item.
3. Seal the box only when all required items are packed with no extras.

## Retrieved Lessons
- **Attribute-driven packing**: `courier` true requires `d (Tasting sample)` and `f (Extra cushioning pad)`. `gift_wrap` true requires `e (Decorative ribbon)`.
- **Fixed policy**: Items are required based on attribute combinations, not item names.
- **No extra items**: Sealing is only allowed when the box contains exactly one unit of each required item and no others.

## Execution Checklist
1. **Check attributes**: `courier` is true, `gift_wrap` is true, `birthday`, `member`, and `first_order` are false.
2. **Identify required items**:
   - `d (Tasting sample)` required for `courier` true.
   - `f (Extra cushioning pad)` required for `courier` true.
   - `e (Decorative ribbon)` required for `gift_wrap` true.
3. **Pack items**:
   - Call `pack("d")`
   - Call `pack("e")`
   - Call `pack("f")`
4. **Seal the box**:
   - Call `seal()` after confirming the box contains exactly one unit of `d`, `e`, and `f`.

## Cautions
- Do not assume items are required based on attribute names alone. Verify each item against the fixed packing policy.
- Ensure no extra items are packed. Only pack items explicitly required by the attributes.
- The sealed box must contain exactly one unit of each required item and no others. Failure to meet this criterion results in a failed task.

Current observations and environment feedback always override this skill.