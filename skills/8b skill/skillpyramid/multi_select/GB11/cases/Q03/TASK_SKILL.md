# Gift Box Packing with Conditional Item Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic for orders with birthday, member, and first_order attributes to pack exactly the required shelf items and seal the box.

## Possible Strategies
1. Evaluate order attributes: birthday=true, member=true, first_order=true
2. Use conditional rules from retrieved skills to determine required items:
   - birthday → include c (Birthday card)
   - member → include a (Tea) and b (Cookies)
   - first_order → include b (Cookies) and d (Tasting sample)
3. Pack exactly one unit of each required item
4. Seal the box when all required items are included

## Retrieved Lessons
- **conditional-item-inclusion**: 
  - birthday → c (Birthday card)
  - member → a (Tea), b (Cookies)
  - first_order → b (Cookies), d (Tasting sample)
- **multi-select-gb11-r12**: 
  - first_order → explicitly requires a (Tea)
- **multi-select-gb11-r10**: 
  - Excludes brand sticker (x) and coaster (y) when gift_wrap is false

## Execution Checklist
1. **Verify order attributes**: birthday=true, member=true, first_order=true, gift_wrap=false
2. **Pack required items**:
   - Call `pack("c")` for birthday card
   - Call `pack("a")` for member (Tea)
   - Call `pack("b")` for member and first_order (Cookies)
   - Call `pack("d")` for first_order (Tasting sample)
3. **Confirm box contents**:
   - Must contain exactly ["c", "a", "b", "d"]
   - No other items (e.g., x, y, e, f)
4. **Seal the box**:
   - Call `seal()` when box contains exactly the required items
   - Reserve one call for sealing (total 12 calls allowed)

## Cautions
- Do not pack extra units or unneeded items (e.g., x, y)
- Verify attribute interactions (e.g., member + first_order both require b)
- If gift_wrap were true, add e (ribbon) and x (sticker) per base rules
- Ensure no item is packed more than once

Current observations and environment feedback always override this skill.