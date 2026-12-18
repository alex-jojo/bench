# Gift Box Packing Policy with Conditional Item Requirements

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items based on gift_wrap attribute and additional conditions, pack exactly one unit of each required item, then seal the box.

## Possible Strategies
1. Verify `gift_wrap` is true
2. Identify core gift wrapping items from base requirements
3. Add conditional items based on `birthday`/`first_order` status
4. Pack exactly one unit of each required item
5. Seal the box with no extraneous items

## Retrieved Lessons
- **Base Items (gift_wrap = true):** Always require `a` (Tea), `b` (Cookies), and `e` (Decorative ribbon) as per `gift-wrap-base-items`.
- **Conditional Items:** 
  - `c` (Birthday card) if `birthday` is true
  - `a` and `b` if `first_order` is true
  - `f` (Extra cushioning pad) if `gift_wrap` is true (from `multi-select-gb04-r20`)
- **Exclusions:** `d`, `x`, `y` are never required under observed conditions.

## Execution Checklist
- **Verify `gift_wrap` is true** (current order attribute)
- **Pack `a` (Tea)** - Base item for gift wrapping
- **Pack `b` (Cookies)** - Base item for gift wrapping
- **Pack `e` (Decorative ribbon)** - Base item for gift wrapping
- **Pack `f` (Extra cushioning pad)** - Required when `gift_wrap` is true
- **Seal the box** after confirming all required items are included (no extras)

## Cautions
- Do not assume item requirements based on attribute names alone
- Ensure exactly one unit per required item
- Avoid adding items not specified in the policy
- Reserve one call for the seal operation
- No item removal is allowed

Current observations and environment feedback always override this skill.