# Gift Box Packing Skill with Conditional Item Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes, pack exactly one unit of each required item, and seal the box according to the store's fixed packing policy.

## Possible Strategies
1. Analyze order attributes (member, first_order, gift_wrap, birthday, courier)
2. Apply conditional rules to identify required items
3. Pack exactly one unit of each required item using `pack(item)` 
4. Seal the box using `seal()` when all required items are included and no extras exist

## Retrieved Lessons
- **Conditional Inclusion Rules**: 
  - `a` (Tea) is required when `member` is true and `first_order` is true
  - `b` (Cookies) is required when `member` is true and `first_order` is true
  - `d` (Tasting sample) is required when `first_order` is true
  - `e` (Decorative ribbon) is required when `gift_wrap` is true
  - `f` (Extra cushioning pad) is required when `courier` is true
  - `c` (Birthday card) is required when `birthday` is true
  - `x` (Brand sticker) and `y` (Coaster) are never required in this profile

## Execution Checklist
1. **Verify order attributes**: 
   - `member` is true
   - `first_order` is true
   - `gift_wrap` is false
   - `birthday` is false
   - `courier` is false

2. **Pack required items**:
   - Call `pack('a')` (Tea) - required for member=true and first_order=true
   - Call `pack('b')` (Cookies) - required for member=true and first_order=true
   - Call `pack('d')` (Tasting sample) - required for first_order=true

3. **Confirm no extra items**:
   - Do not include `c` (Birthday card) - birthday is false
   - Do not include `e` (Decorative ribbon) - gift_wrap is false
   - Do not include `f` (Extra cushioning pad) - courier is false
   - Do not include `x` (Brand sticker) or `y` (Coaster) - never required

4. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly `a`, `b`, and `d`

## Cautions
- Do not assume item requirements based on attribute names
- Verify all conditions explicitly stated in policy
- Avoid adding extra items even if attributes suggest possible inclusion
- Ensure no items are missed due to attribute combinations
- Reserve one call to seal the box (total of 3 pack calls + 1 seal call = 4 calls used)

Current observations and environment feedback always override this skill.