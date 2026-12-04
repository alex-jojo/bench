# Gift Box Conditional Pack Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack gift boxes for orders with attributes: `birthday: true`, `courier: true`, `first_order: true`, using conditional rules for item inclusion based on profile attributes.  

## Possible Strategies  
1. Evaluate each shelf item against the current profile's attributes (`birthday`, `courier`, `first_order`) to determine inclusion.  
2. Use conditional logic from retrieved skills to include/exclude items like `c` (Birthday card), `a` (Tea), and potentially `e`/`f` (Decorative ribbon, Extra cushioning pad).  

## Retrieved Lessons  
- **multi-select-gb05-r01**: Items `a` (Tea) and `b` (Cookies) are required for `first_order: true` and `gift_wrap: true`. However, `gift_wrap` is false in this case, so `b` is excluded.  
- **multi-select-gb05-r08**: `a` (Tea) is required if `first_order: true`.  
- **multi-select-gb05-r15**: `c` (Birthday card) is required if `birthday: true`.  

## Execution Checklist  
1. **Pack `a` (Tea)**: Required due to `first_order: true` (from multi-select-gb05-r08).  
2. **Pack `c` (Birthday card)**: Required due to `birthday: true` (from multi-select-gb05-r15).  
3. **Exclude `b` (Cookies)**: Not required as `gift_wrap: false` (from multi-select-gb05-r01).  
4. **Exclude `d` (Tasting sample)**: Not required as `gift_wrap: false` (from multi-select-gb05-r08).  
5. **Exclude `x` (Brand sticker)**: Not required as `member: false` (from multi-select-gb05-r01).  
6. **Exclude `y` (Coaster)**: Not required as `gift_wrap: false` (from multi-select-gb05-r01).  
7. **Exclude `e` (Decorative ribbon) and `f` (Extra cushioning pad)**: No explicit rules for `courier: true` in the current context (retrieved skills do not specify).  
8. **Seal the box**: Confirm exactly one unit of `a` and `c` are present, with no other items.  

## Cautions  
- Do not assume inclusion of items like `e` or `f` without explicit rules tied to `courier: true`.  
- Verify that `gift_wrap: false` excludes `b` and `y`.  
- Ensure no items are added beyond those explicitly required by the profile attributes.  

Current observations and environment feedback always override this skill.