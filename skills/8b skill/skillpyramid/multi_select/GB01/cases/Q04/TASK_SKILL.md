# Gift Box Packing Based on Customer Profile and Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box using conditional rules tied to order attributes like customer profile (first_order, member) and order specifics (birthday, gift_wrap).

## Possible Strategies
1. **Evaluate core attributes**: Check `first_order`, `member`, and other order attributes
2. **Apply profile-specific rules**:
   - For `first_order`=true: Include Tea (a) and Tasting sample (d)
   - For `member`=true: Include Cookies (b)
   - For `gift_wrap`=false: Exclude Decorative ribbon (e)
   - For `courier`=false: Exclude Extra cushioning pad (f)
3. **Verify exclusions**: Ensure no unneeded items (like Brand sticker x or Coaster y) are added
4. **Seal** only when the box contains exactly the required items

## Retrieved Lessons
- From *gift-box-packing-by-attributes*: 
  - `first_order` requires Tea (a) and Tasting sample (d)
  - `member` requires Cookies (b)
  - `gift_wrap`=false excludes Decorative ribbon (e)
- From *multi-select-gb01-r11*: 
  - `first_order` and `member` combination confirms a, b, d as required
  - `courier`=false excludes f
- From *multi-select-gb01-r06*: 
  - Tasting sample (d) is always included for first_order
  - Brand sticker (x) and Coaster (y) have unresolved rules but should be excluded unless explicitly required

## Execution Checklist
1. **Check attributes**: Confirm `first_order`=true, `member`=true, `gift_wrap`=false, `courier`=false
2. **Pack required items**:
   - `pack("a")` (Tea) for first_order
   - `pack("b")` (Cookies) for member status
   - `pack("d")` (Tasting sample) for first_order
3. **Verify exclusions**:
   - Do **not** pack e (Decorative ribbon) due to `gift_wrap`=false
   - Do **not** pack f (Extra cushioning pad) due to `courier`=false
   - Do **not** pack x (Brand sticker) or y (Coaster) as they lack confirmed rules
4. **Seal** the box after confirming exactly 3 items (a, b, d) are present

## Cautions
- Avoid adding extra items even if they appear on the shelf
- Double-check attribute values against the order slip
- If unsure about an item, skip it to prevent incorrect inclusion
- Reserve one call to seal the box after confirming exact item counts
- This strategy assumes standard attribute-to-item mappings; adjust for unique combinations