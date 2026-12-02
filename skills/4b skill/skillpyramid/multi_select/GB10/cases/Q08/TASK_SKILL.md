# Gift Packing Based on Profile Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on customer profile attributes (member, courier) and order specifics (birthday, first_order, gift_wrap). Seal the box when complete.

## Possible Strategies
1. **Evaluate order attributes** to determine required items:
   - **Always required**: a (Tea), b (Cookies)
   - **Conditional requirements**:
     - d (Tasting sample) if courier is true
     - x (Brand sticker) if member is true
2. **Pack exactly one unit of each required item** based on attribute conditions.
3. **Seal the box** only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Always required items**: a (Tea), b (Cookies) are always included.
- **Conditional requirements**:
  - d (Tasting sample) is required when courier is true.
  - x (Brand sticker) is required when member is true.
- **Excluded items**:
  - c (Birthday card) is excluded when birthday is false.
  - e (Decorative ribbon) is excluded when gift_wrap is false.
  - y (Coaster) is excluded when first_order is false.
  - f (Extra cushioning pad) is excluded when gift_wrap is false.

## Execution Checklist
1. **Check attributes**:
   - Member is true → pack x (Brand sticker)
   - Courier is true → pack d (Tasting sample)
   - Always pack a (Tea) and b (Cookies)
2. **Pack items**:
   - Call `pack("a")`
   - Call `pack("b")`
   - Call `pack("d")`
   - Call `pack("x")`
3. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly one unit of each required item (a, b, d, x) and no others.

## Cautions
- **Attribute combinations**: Ensure no item is required by more than two attributes.
- **Unresolved uncertainties**: x (Brand sticker) is required for member, but its inclusion may depend on untested conditions.
- **Sealing**: Only seal when the box contains exactly one unit of each required item and no extras. Extra packs or invalid calls result in a failed box.