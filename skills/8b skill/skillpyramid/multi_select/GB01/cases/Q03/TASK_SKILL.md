# Gift Packing Skill for Profile: birthday=true, member=true, first_order=true, gift_wrap=false, courier=false

## Purpose
Select and pack exactly one unit of each required shelf item based on order attributes, then seal the box.

## Possible Strategies
1. Use conditional rules from retrieved skills to identify required items
2. Pack items based on these rules in any order
3. Seal the box only when all required items are included and no extras are present

## Retrieved Lessons
- **conditional-item-inclusion**: Include item c (Birthday card) when birthday=true
- **multi-select-gb01-r11**: 
  - Include a (Tea) when member=true and first_order=true
  - Include b (Cookies) when member=true and first_order=true
  - Include d (Tasting sample) when first_order=true
- **multi-select-gb01-r02**: 
  - Include b (Cookies) when gift_wrap=false (which applies here)
  - Include a (Tea) when member=false or first_order=true (first_order=true applies)

## Execution Checklist
1. **Verify attributes**: birthday=true, member=true, first_order=true, gift_wrap=false, courier=false
2. **Pack required items**:
   - Pack `a` (Tea) - required by member=true and first_order=true
   - Pack `b` (Cookies) - required by member=true and first_order=true
   - Pack `d` (Tasting sample) - required by first_order=true
   - Pack `c` (Birthday card) - required by birthday=true
3. **Do not pack**:
   - `e` (Decorative ribbon) - gift_wrap=false
   - `f` (Extra cushioning pad) - courier=false
   - `x` (Brand sticker) - never required in this profile
   - `y` (Coaster) - never required in this profile
4. **Seal the box** only after confirming:
   - Exactly four items (a, b, d, c) are present
   - No other items are included
   - All required items are accounted for

## Cautions
- Do not include items outside the specified list (a, b, d, c)
- Verify that no extra items are added during packing
- Seal only when the box contains exactly the required items
- This profile does not require items handled by other skills (e.g., conditional-item-inclusion for courier or gift_wrap)

Current observations and environment feedback always override this skill.