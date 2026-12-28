# Pack and Seal Gift Box for Birthday Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a birthday order and seal the box according to the store's fixed packing policy.

## Possible Strategies
1. Identify required items based on the birthday attribute and other relevant order attributes.
2. Pack one unit of each required item.
3. Seal the box only after confirming exactly one unit of each required item is present.

## Retrieved Lessons
- **Birthday card (c)** is required when `birthday` is true.
- **Extra cushioning pad (f)** is required when `courier` is true, but `courier` is false in this profile.
- **Brand sticker (x)** is required when `member` is true, but `member` is false in this profile.
- **Decorative ribbon (e)** is required when `gift_wrap` is true, but `gift_wrap` is false in this profile.
- **Tasting sample (d)** and **coaster (y)** have no clear requirements in this profile.

## Execution Checklist
1. **Pack** `c` (Birthday card) as it is required when `birthday` is true.
2. Confirm the box contains exactly one unit of `c`.
3. **Seal** the box after confirming the required item is packed.

## Cautions
- Ensure no extra items are packed.
- Only seal the box after all required items are included.
- The store's policy may vary, so always verify with the current observation and environment feedback.