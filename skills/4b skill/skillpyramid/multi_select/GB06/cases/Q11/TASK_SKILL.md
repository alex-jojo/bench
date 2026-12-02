# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on customer order attributes (first_order, birthday, courier, gift_wrap, member) and seal the box when criteria are met.

## Possible Strategies
1. Evaluate order attributes: birthday, member, courier, gift_wrap, first_order.
2. Apply item-specific rules:
   - a (Tea): Required if member is true (or first_order is true).
   - d (Tasting sample): Required if courier is true.
   - e (Decorative ribbon): Required if gift_wrap is true.
   - f (Extra cushioning pad): Required if courier is true.
   - x (Brand sticker): Required if member is true.
   - y (Coaster): Required if gift_wrap is true.
3. Pack exactly one unit of each required item.
4. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **attribute-driven-gift-packing**: Maps items to attributes (e.g., member → x, courier → d/f).
- **gift-packing-based-on-order-attributes**: Defines explicit rules for item inclusion based on attributes.
- **multi-select-gb06-r09**: Confirms that courier and gift_wrap trigger d, e, f, and member triggers x.
- **multi-select-gb06-r13**: Highlights that first_order may trigger a and b, but this profile lacks first_order.

## Execution Checklist
1. Check order attributes: birthday=false, member=true, courier=true, gift_wrap=true, first_order=false.
2. Determine required items:
   - a (Tea): Required by member (true).
   - d (Tasting sample): Required by courier (true).
   - e (Decorative ribbon): Required by gift_wrap (true).
   - f (Extra cushioning pad): Required by courier (true).
   - x (Brand sticker): Required by member (true).
   - y (Coaster): Required by gift_wrap (true).
3. Pack each required item once: `pack(a)`, `pack(d)`, `pack(e)`, `pack(f)`, `pack(x)`, `pack(y)`.
4. Confirm box contains exactly one unit of each required item.
5. Seal the box using `seal()`.

## Cautions
- Avoid over-packing: Only include items explicitly required by attributes.
- Ensure no extra items (e.g., b, c, etc.) are added.
- Profile-specific rules (e.g., member → x) may override general mappings.
- Current observations and environment feedback always override this skill.