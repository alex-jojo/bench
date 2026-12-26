# Gift Box Packing Rules Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes (birthday, first_order, gift_wrap) and seal the box with exactly one unit of each required item.

## Possible Strategies
1. Evaluate order attributes: birthday=true, first_order=true, gift_wrap=true
2. Use conditional logic to select required items:
   - Birthday (true) → Include "c" (Birthday card)
   - Gift wrap (true) → Include "a" (Tea), "b" (Cookies), "e" (Ribbon), "f" (Cushioning pad)
   - First order (true) → Include "b" (Cookies) and "d" (Tasting sample)
3. Pack exactly one unit of each required item
4. Seal the box when it contains only the required items

## Retrieved Lessons
- **conditional-item-inclusion**: Items are included based on attribute triggers (birthday → "c", gift_wrap → "a","b","e","f", first_order → "b","d")
- **multi-select-gb10-r18**: Gift wrap requires "a","b","e","f" when true
- **multi-select-gb10-r16**: Birthday adds "c" to the packing list
- **multi-select-gb10-r15**: First order adds "b" and "d" when true

## Execution Checklist
- **Check order attributes**: birthday=true, first_order=true, gift_wrap=true
- **Pack "c"** (Birthday card) - 1 unit
- **Pack "a"** (Tea) - 1 unit
- **Pack "b"** (Cookies) - 1 unit
- **Pack "d"** (Tasting sample) - 1 unit
- **Pack "e"** (Ribbon) - 1 unit
- **Pack "f"** (Cushioning pad) - 1 unit
- **Seal** the box when it contains exactly ["a","b","c","d","e","f"]

## Cautions
- Ensure no extra items are added beyond the required list
- Verify the box contains exactly one unit of each required item before sealing
- Do not pack items not explicitly required by the attribute conditions
- Reserve one call to seal the box after all required items are packed
Current observations and environment feedback always override this skill.