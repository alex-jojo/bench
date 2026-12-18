# Gift Box Packing Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply attribute-based rules to select required items, pack exactly one unit of each, then seal the box based on order attributes (birthday, member, courier).

## Possible Strategies
1. **Birthday card (c):** Required when `birthday` is true (confirmed in R03, R10, R14)
2. **Extra cushioning pad (f):** Required when `courier` is true (confirmed in R01, R09, R15)
3. **Brand sticker (x):** Required when `member` is true (confirmed in R12, R15)

## Retrieved Lessons
- Birthday card (c) is mandatory for birthday orders
- Courier delivery (courier=true) requires extra cushioning (f)
- Store members (member=true) need brand sticker (x)
- Gift wrapping (gift_wrap) and first_order conditions are not active in this profile

## Execution Checklist
- **Check order attributes:** birthday=true, courier=true, member=true
- **Pack required items:** 
  - pack("c") for birthday card
  - pack("f") for cushioning pad
  - pack("x") for brand sticker
- **Verify box contents:** Must contain exactly ["c", "f", "x"] with no extras
- **Seal the box:** Call seal() after confirming all required items are packed

## Cautions
- Do not include items for unmet conditions (gift_wrap=false, first_order=false)
- Ensure no duplicate packs or missing items
- Reserve one call for sealing
Current observations and environment feedback always override this skill.