# Attribute-Driven Gift Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (birthday, member, courier) and seal the box when complete.

## Possible Strategies
1. Identify required items using the fixed packing policy:
   - Birthday: Include birthday card (c) when "Birthday occasion" is true
   - Member: Include brand sticker (x) when customer is a store member
   - Courier: Include tasting sample (d), extra cushioning pad (f), and coaster (y) for courier delivery
   - Tea (a) and Cookies (b) are required when member is true (regardless of first_order)
   - Decorative ribbon (e) is required when gift_wrap is true (not applicable here)

2. Verify that each required item is packed exactly once
3. Seal the box when all required items are present

## Retrieved Lessons
- Birthday card (c) is required when birthday is true
- Brand sticker (x) is required when member is true
- Tasting sample (d), extra cushioning pad (f), and coaster (y) are required for courier delivery
- Tea (a) and Cookies (b) are required when member is true

## Execution Checklist
1. Check if birthday is true (current profile: true) → pack item c
2. Check if member is true (current profile: true) → pack items a, b, x
3. Check if courier is true (current profile: true) → pack items d, f, y
4. Confirm box contains exactly one unit of each required item (a, b, c, d, f, y, x)
5. Call seal() when box is complete

## Cautions
- Only pack items explicitly required by the policy
- Do not add extra items or duplicate required items
- Courier delivery requires tasting sample (d), extra cushioning pad (f), and coaster (y)
- Always verify that the box contains exactly one unit of each required item before sealing