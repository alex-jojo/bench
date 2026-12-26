# Gift Box Packing with No Active Flags

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box when no order attributes (birthday, member, first_order, gift_wrap, courier) are active, ensuring exactly one unit of each required item is included and the box is sealed correctly.

## Possible Strategies
1. **Evaluate Attributes**: Confirm all order attributes are false (`birthday: false`, `member: false`, `first_order: false`, `gift_wrap: false`, `courier: false`).  
2. **Determine Required Items**: Based on the store's fixed policy, no items are required when no attributes are active.  
3. **Pack Items**: Since no items are required, skip packing.  
4. **Seal the Box**: Call `seal()` when the box is empty (no required items to pack).  

## Retrieved Lessons
- **gift-box-packing-policy-based-on-order-attributes**: Items depend on up to two attributes. When no attributes are active, no items are required.  
- **conditional-gift-box-packing-framework**: Validate that no items are packed unless explicitly required by attributes.  
- **multi-select-gb08-r04**: Items like `d`, `c`, `e`, etc., are conditional on active attributes (e.g., `courier`, `birthday`, `gift_wrap`). With all attributes false, these items are not required.  

## Execution Checklist
- **Step 1**: Confirm all order attributes are false.  
- **Step 2**: Verify no shelf items are required by the policy (e.g., `d`, `c`, `e`, `a`, `b`, `f`, `x`, `y` are not required when no flags are active).  
- **Step 3**: Call `seal()` only if the box is empty (no required items to pack).  

## Cautions
- **No Extraneous Items**: Avoid packing any items if they are not explicitly required by the policy.  
- **Sealing Condition**: Ensure the box is sealed only when it contains exactly the required items (none in this case).  
- **Policy Compliance**: Rely on the store's fixed policy that no items are required when no attributes are active.  

Current observations and environment feedback always override this skill.