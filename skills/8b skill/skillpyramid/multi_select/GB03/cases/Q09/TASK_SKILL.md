# Attribute-Driven Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box based on order attributes using conditional logic. This skill integrates attribute-based rules from historical data to ensure exact item quantities with no unneeded items.

## Possible Strategies
1. **Core Items**: Always include a (Tea) and b (Cookies) as foundational components.
2. **Conditional Items**:
   - Include c (Birthday card) if birthday is true
   - Include d (Tasting sample) if first_order or gift_wrap is true
   - Include f (Extra cushioning pad) if courier is true
   - Include e (Decorative ribbon) if gift_wrap is true (confirmed in R11)
3. **Validation**:
   - Ensure no unneeded items are packed (e.g., y (Coaster) is excluded unless confirmed)
   - Confirm exact quantities for all required items
4. **Sealing**: Finalize the box only when it contains precisely the required items with no extras.

## Retrieved Lessons
- **Core Items**: a (Tea) and b (Cookies) are always required (attribute-driven-item-inclusion)
- **Gift Wrap Requirements**: a, b, f required when gift_wrap is true (multi-select-gb03-r08)
- **First Order Requirements**: b and d required when first_order is true (multi-select-gb03-r09)
- **Birthday Requirement**: c required when birthday is true (multi-select-gb03-r11)
- **Courier Requirement**: f required when courier is true (multi-select-gb03-r09)

## Execution Checklist
- **Check Attributes**: birthday=true, courier=true, first_order=true, gift_wrap=true, member=true
- **Pack Items**:
  - Pack a (Tea) - Core item
  - Pack b (Cookies) - Core item and first_order requirement
  - Pack c (Birthday card) - Birthday requirement
  - Pack d (Tasting sample) - First_order and gift_wrap requirements
  - Pack f (Extra cushioning pad) - Courier requirement
- **Verify**:
  - No unneeded items (e.g., y (Coaster) excluded)
  - Exactly one unit of each required item
- **Seal**: Call seal() when box contains [a, b, c, d, f]

## Cautions
- Ensure no extra items are added (e.g., e (Decorative ribbon) requires confirmation)
- Verify attribute conditions match historical patterns (e.g., gift_wrap requires e in R11)
- Avoid packing items with unresolved conditions (e.g., x (Brand sticker))
- Reserve one call to seal the box after confirming exact requirements

Current observations and environment feedback always override this skill.