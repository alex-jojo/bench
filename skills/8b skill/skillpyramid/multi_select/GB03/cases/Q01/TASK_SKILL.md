# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required for the gift box based on order attributes and pack exactly one unit of each required item before sealing.

## Possible Strategies
1. Analyze order attributes (birthday, member, first_order, gift_wrap, courier)
2. Apply fixed packing policy to determine required items
3. Pack exactly one unit of each required item
4. Seal the box when all required items are included

## Retrieved Lessons
- **multi-select-gb03-r07**: Items are required based on specific attribute combinations. For example:
  - **b (Cookies)** is required when `first_order` is false
  - **d (Tasting sample)** is required when `gift_wrap` is false
- **multi-select-gb03-r09**: Confirms that items like `d` are packed when `gift_wrap` is false, aligning with the current profile
- **multi-select-gb03-r12**: Demonstrates that `d` is required when `first_order` is true, but this profile has `first_order` false

## Execution Checklist
1. **Check current profile attributes**: All attributes are false (`birthday`: false, `member`: false, `first_order`: false, `gift_wrap`: false, `courier`: false)
2. **Determine required items**:
   - **b (Cookies)**: Required when `first_order` is false ✅
   - **d (Tasting sample)**: Required when `gift_wrap` is false ✅
   - Other items (a, c, e, f, x, y) are not required based on current attributes
3. **Pack items**:
   - Call `pack("b")`
   - Call `pack("d")`
4. **Seal the box**:
   - Call `seal()` after confirming exactly one unit of each required item is present

## Cautions
- Do not assume item requirements based solely on attribute names
- The fixed policy may require items even when attributes are false
- Historical records show quantity comparisons for identical order attributes
- Ensure no extra items are included in the box
- Reserve one call to finish (seal)