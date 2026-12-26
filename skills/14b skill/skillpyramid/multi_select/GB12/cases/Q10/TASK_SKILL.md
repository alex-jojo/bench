# Gift Box Attribute Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift box packing with strict attribute-based item inclusion checks for orders with birthday=true, member=true, courier=true

## Possible Strategies
1. Evaluate each shelf item against the order's birthday, member, and courier attributes using predefined inclusion rules
2. Pack each required item exactly once (no duplicates)
3. Seal the box only when all required items are present in correct quantities

## Retrieved Lessons
- Attribute-based inclusion checks require evaluating items against order attributes (birthday, member, courier) rather than assuming based on item names
- Strict validation ensures exactly one unit of each required item is packed
- Courier delivery may require specific items not indicated by name (e.g., extra cushioning)

## Execution Checklist
1. Check if "Birthday card" (c) is required: Yes (birthday=true)
2. Check if "Extra cushioning pad" (f) is required: Yes (courier=true)
3. Verify no other items are required based on attribute rules (member=true does not trigger additional items in this profile)
4. Pack each required item exactly once using pack(item)
5. Seal the box using seal() when all requirements are met

## Cautions
- Do not add items not explicitly required by attribute rules
- Verify count requirements strictly (exactly one unit per required item)
- Courier delivery may require specific items not indicated by name
- Current observations and environment feedback always override this skill