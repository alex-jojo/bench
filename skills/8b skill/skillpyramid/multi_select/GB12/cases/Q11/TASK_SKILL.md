# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to include in a gift box based on order attributes like membership, first-time purchase, gift wrapping, and delivery method.

## Possible Strategies
1. Check order attributes: courier=true, gift_wrap=true, member=true, first_order=false, birthday=false
2. Apply packing rules based on these attributes:
   - Always include: 
     - f (Extra cushioning pad) - courier is true
     - x (Brand sticker) - member is true
     - y (Coaster) - member is true
   - Conditional inclusions:
     - a (Tea) - member is true
     - b (Cookies) - member is true
     - d (Tasting sample) - gift_wrap is true
     - e (Decorative ribbon) - gift_wrap is true
   - Exclude:
     - c (Birthday card) - birthday is false
3. Verify exactly one unit of each required item
4. Seal the box

## Retrieved Lessons
- Always include f when courier is true (confirmed in R03, R08, R10, R14, R18, R19)
- x and y are required for members or first-time orders
- d and e are required for gift wrapping or first-time orders
- c is only needed for birthdays
- Avoid e when gift_wrap is false (R03, R04)

## Execution Checklist
- Confirm courier=true → include f
- Confirm member=true → include x and y
- Confirm gift_wrap=true → include d and e
- Confirm birthday=false → exclude c
- Confirm member=true → include a and b
- Verify exactly one unit of each required item (a, b, d, e, f, x, y)
- Call seal() when box contains exactly these items

## Cautions
- Assumes policy constraints are correctly implemented
- Some conditions are untested (e.g., y when courier is true)
- Avoid adding extra items or omissions
- Verify all required items are included before sealing

Current observations and environment feedback always override this skill.