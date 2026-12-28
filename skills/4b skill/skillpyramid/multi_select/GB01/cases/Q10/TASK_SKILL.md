# Gift Box Packing Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for this order and seal the box. The required items are determined by the order's birthday, member, and courier attributes.

## Possible Strategies
1. Check if "Birthday occasion" is marked Yes (birthday is true) → include "Birthday card" (c).
2. Check if the customer is a store member (member is true) → include "Brand sticker" (x).
3. Check if delivery is courier (courier is true) → include "Decorative ribbon" (e).

## Retrieved Lessons
- **Birthday card (c)** is required when "Birthday occasion" is true (as per multiple skills).
- **Brand sticker (x)** is required when the customer is a store member (as per multiple skills).
- **Decorative ribbon (e)** is required when delivery is courier (as per multiple skills).

## Execution Checklist
- **Pack** "Birthday card" (c) if birthday is true.
- **Pack** "Brand sticker" (x) if member is true.
- **Pack** "Decorative ribbon" (e) if courier is true.
- **Seal** the box only after confirming exactly one unit of each required item is present and no other items are included.

## Cautions
- The policy requires exactly one unit of each required item and no extras.
- If environmental feedback contradicts expected outcomes (e.g., missing items), adjust the strategy accordingly.
- Do not include items not explicitly required by the order attributes.