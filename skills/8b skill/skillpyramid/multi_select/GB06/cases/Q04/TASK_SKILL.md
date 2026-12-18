# Gift Box Packing for First Order (No Gift Wrap)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a first-order purchase with no gift wrapping, then seal the box according to the fixed packing policy.

## Possible Strategies
1. Verify order attributes: first_order=true, gift_wrap=false
2. Include tasting sample (d) due to first_order status
3. Include cookies (b) due to first_order status
4. Include tea (a) due to first_order status
5. Exclude all other items based on attribute conditions

## Retrieved Lessons
- From gift-box-packing-rules: 
  - Tasting sample (d) is required for first_order
  - Cookies (b) are required for first_order
  - Tea (a) is required for first_order
  - All other items depend on attributes not satisfied in this scenario

## Execution Checklist
- Verify first_order is true and gift_wrap is false in order attributes
- Pack one unit of tasting sample (d)
- Pack one unit of cookies (b)
- Pack one unit of tea (a)
- Ensure no other items are added to the box
- Call seal() when box contains exactly [d, b, a]

## Cautions
- Do not include birthday card (c) despite being in the box in some scenarios - this order has birthday=false
- Avoid adding coaster (y) as its inclusion conditions are unresolved
- Confirm no extra units of required items are packed
- Reserve one call to seal the box after all required items are added

Current observations and environment feedback always override this skill.