

## Item Requirement Rules
- If birthday is true, include item c (Birthday card)
- If first_order is true, include item x (Brand sticker)
- If gift_wrap is true, include items e (Ribbon) and c (Birthday card)
- If courier is true, include item f (Extra cushioning)
- If member is true, include item y (Coaster)
- Always exclude items not covered by these conditions
- Always exclude y (Coaster) when gift_wrap=false

## Sealing Protocol
1. Count required items using attribute-based rules
2. Confirm box contains exactly one unit of each required item
3. Ensure no unneeded items are present
4. Only call seal when all criteria are met

## Core Packing Rule
Always include items a (Tea) and b (Cookies) as base components. Add e (Ribbon) when gift_wrap is true, otherwise add f (Cushioning).

Ensure no extra items are added beyond the required ones.
