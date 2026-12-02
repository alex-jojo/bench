# Gift Box Packing for Courier & Gift Wrap Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack items e (decorative ribbon) and f (extra cushioning pad) based on gift_wrap and courier attributes, then seal the box.

## Possible Strategies
Use conditional packing rules: pack e when gift_wrap is true, pack f when courier is true. Seal the box after adding required items.

## Retrieved Lessons
- **pack-decorative-ribbon-and-cushioning-pad**: Packs e when gift_wrap is true and f when courier is true
- **multi-select-gb02-r18**: Implements ribbon/cushioning logic for gift box profiles

## Execution Checklist
1. Check if gift_wrap is true (requires decorative ribbon e)
2. Check if courier is true (requires cushioning pad f)
3. Use `pack(e)` if gift_wrap is true
4. Use `pack(f)` if courier is true
5. Call `seal()` when exactly one unit of required items is present and no extras

## Cautions
Only items e and f are required for this profile; avoid adding any other items from the shelf. Do not pack items a, b, c, d, x, or y. Confirm courier and gift_wrap attributes are true before packing.