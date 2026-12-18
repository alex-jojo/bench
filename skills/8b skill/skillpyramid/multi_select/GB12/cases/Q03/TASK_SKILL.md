# Gift Box Packing Decision Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select and pack exactly one unit of each required shelf item based on order attributes, then seal the box according to the fixed packing policy.

## Possible Strategies
1. Analyze order attributes (birthday, member, first_order, gift_wrap, courier)
2. Apply attribute-based inclusion rules from the gift-box-packing-rules
3. Pack required items in any order
4. Seal the box when all required items are included exactly once

## Retrieved Lessons
- Always include:
  - `x` (Brand sticker) when member or first_order is true
  - `y` (Coaster) when member or first_order is true
  - `c` (Birthday card) when birthday is true
  - `a` (Tea) when member or first_order is true
  - `b` (Cookies) when member or first_order is true
- Avoid:
  - `e` (Ribbon) when gift_wrap is false
  - `f` (Cushioning pad) when courier is false
- Seal only when box contains exactly the required items

## Execution Checklist
1. Verify order attributes: birthday=true, member=true, first_order=true, gift_wrap=false, courier=false
2. Confirm required items:
   - `a` (Tea) - member/first_order true
   - `b` (Cookies) - member/first_order true
   - `c` (Birthday card) - birthday true
   - `x` (Brand sticker) - member/first_order true
   - `y` (Coaster) - member/first_order true
3. Execute pack operations in any order:
   - pack(a)
   - pack(b)
   - pack(c)
   - pack(x)
   - pack(y)
4. Call seal() when box contains exactly these items (no extras, no omissions)

## Cautions
- Do not assume item requirements based on name alone
- Verify attribute interactions for multi-condition requirements
- Preserve packing order flexibility as per policy
- Ensure no extra items are packed
- Confirm all required items are included exactly once before sealing

Current observations and environment feedback always override this skill.