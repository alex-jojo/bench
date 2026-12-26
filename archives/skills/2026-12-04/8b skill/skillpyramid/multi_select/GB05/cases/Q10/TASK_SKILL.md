# Attribute-Driven Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes and seal the box using conditional item inclusion rules.

## Possible Strategies
1. Identify required items using attribute combinations:
   - **Birthday (true)**: Include c (Birthday card) and e (Decorative ribbon)
   - **Courier (true)**: Include d (Tasting sample), f (Extra cushioning pad), and x (Brand sticker)
   - **Member (true)**: Ensure x (Brand sticker) is included
   - **Gift Wrap (false)**: Exclude y (Coaster)
2. Pack one unit of each required item
3. Seal the box with exactly the required items

## Retrieved Lessons
- **Attribute-to-Item Mapping**: Use birthday, member, and courier attributes to determine required items
- **Courier Rules**: Always include d, f, and x for courier delivery
- **Member Bonus**: Add x (Brand sticker) when member is true
- **Gift Wrap Exclusion**: Exclude y (Coaster) when gift_wrap is false

## Execution Checklist
- **Check order attributes**: birthday=true, member=true, courier=true, gift_wrap=false
- **Pack items**:
  - Pack c (Birthday card) for birthday=true
  - Pack e (Decorative ribbon) for birthday=true
  - Pack d (Tasting sample) for courier=true
  - Pack f (Extra cushioning pad) for courier=true
  - Pack x (Brand sticker) for member=true and courier=true
- **Verify**:
  - No unneeded items (exclude y for gift_wrap=false)
  - Exactly one unit of each required item
- **Seal** the box when all required items are packed and no extras are present

## Cautions
- Ensure no extra items are packed (e.g., avoid adding y when gift_wrap=false)
- Verify attribute combinations (e.g., x is required for both member=true and courier=true)
- Reserve one call for sealing (total 12 calls allowed)
- Confirm items from the shared mapping are included as per attribute-to-item-mapping
- Ensure no unneeded items are included (specifically exclude y)

Current observations and environment feedback always override this skill.