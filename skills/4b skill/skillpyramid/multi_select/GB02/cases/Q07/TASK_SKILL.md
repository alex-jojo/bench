# Gift Box Packing Policy Abstract

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a high-level framework for determining required items based on order attributes and packing policy.

## Possible Strategies
1. Evaluate each shelf item against order attributes (birthday, gift_wrap, courier) to determine required items.
2. Items are required based on up to two attributes. Pack exactly one unit of each required item and seal the box.

## Retrieved Lessons
- **gift-box-packing-policy**: Attribute-based item selection (e.g., gift_wrap → decorative ribbon).
- **multi-select-gb02-r19**: gift_wrap true → decorative ribbon (e) required.
- **multi-select-gb02-r07**: first_order and gift_wrap → tea (a) and cookies (b) required, but first_order is false here.

## Execution Checklist
1. **Check order attributes**: birthday=false, gift_wrap=true, courier=true.
2. **Determine required items**:
   - **e (Decorative ribbon)**: Required when gift_wrap is true (confirmed by multi-select-gb02-r19).
   - **No other items** are required based on current attributes (birthday=false, member=false, first_order=false, courier=true).
3. **Pack exactly one unit of each required item**:
   - Call `pack('e')`.
4. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly one unit of each required item and no extras.

## Cautions
- Do not assume items are required based on attribute names. Follow the fixed packing policy strictly.
- Avoid adding extra items not required by attributes.
- Courier true does not directly influence item selection in this profile.
- Ensure the sealed box contains only required items and exactly one unit of each.