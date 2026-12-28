# Pack and Seal Gift Box for Birthday, First Order, and Member

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a birthday order with first purchase and store membership, then seal the box.

## Possible Strategies
1. Identify required items based on the current profile attributes (birthday: true, first_order: true, member: true).
2. Pack items a (Tea), b (Cookies), c (Birthday card), e (Decorative ribbon), and x (Brand sticker) as they are explicitly required by the profile.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **pack-birthday-card-on-birthday**: Required to pack the birthday card (c) when birthday is true.
- **multi-select-gb03-r18**: Indicates that items a (Tea), b (Cookies), and x (Brand sticker) are required when first_order and member are true.
- **multi-select-gb03-r17**: Specifies that e (Decorative ribbon) is required when birthday is true.

## Execution Checklist
1. **Pack** item `a` (Tea) if `first_order` and `member` are true.  
2. **Pack** item `b` (Cookies) if `member` is true.  
3. **Pack** item `c` (Birthday card) if `birthday` is true.  
4. **Pack** item `e` (Decorative ribbon) if `birthday` is true.  
5. **Pack** item `x` (Brand sticker) if `member` is true.  
6. **Seal** the box only when it contains exactly one unit of each required item (a, b, c, e, x) and no others.

## Cautions
- Do not pack items d (Tasting sample), f (Extra cushioning pad), or y (Coaster) as they are not required by the current profile.  
- Ensure no extra items are added beyond the required ones.  
- Verify that the box contains exactly one unit of each required item before sealing.  
- Current environment feedback always overrides this skill.