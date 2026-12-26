# Gift Box Policy Execution for Gift Wrap Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply the store's fixed packing policy for gift-wrap orders, ensuring exactly one unit of each required item is packed and no extraneous items are included.

## Possible Strategies
1. Evaluate shelf items against rules tied to order attributes
2. Pack required items exactly once each
3. Verify box contents before sealing

## Retrieved Lessons
- Core gift box rules (multi-select-gb01-r15) require:
  - Item `e` (Decorative ribbon) when `gift_wrap` is true
  - Item `f` (Extra cushioning pad) when `courier` is true
- Courier delivery rules (multi-select-gb01-r20) confirm `f` is only needed with `courier`=true
- Profile-specific rules (multi-select-gb01-r03) confirm `a`/`b` are only needed with `member`=true

## Execution Checklist
1. Confirm `gift_wrap` is true (current profile)
2. Apply core rules:
   - Add `e` (Decorative ribbon) for gift wrap
   - Skip `f` (courier is false)
   - Skip `c` (birthday is false)
3. Verify no other items are required:
   - `a`/`b`/`d`/`x`/`y` not needed with current attributes
4. Pack each required item exactly once
5. Seal only when box contains exactly one unit of required items (only `e` in this case)

## Cautions
- Must avoid adding items not required by current profile (e.g., `a`, `b`, `c`, `f`)
- Must not exceed one unit per required item
- Must seal only when box is complete (no missing or extra items)

Current observations and environment feedback always override this skill.