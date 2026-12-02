# Gift Box Packing for First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for first-time customers by applying attribute-driven item inclusion rules, ensuring exactly one unit of each required item is included before sealing.

## Possible Strategies
1. Identify required items based on `first_order: true` and other attributes
2. Apply conditional rules from shared mapping logic
3. Pack mandatory items unconditionally
4. Exclude items not specified by the rules
5. Seal only when the box contains exactly the required items

## Retrieved Lessons
- **Always required items**: Tea (a) and Cookies (b) are mandatory for all orders (from multi-select-gb05-r10)
- **Conditional exclusions**: 
  - Decorative ribbon (e) and Coaster (y) are excluded when `gift_wrap` is false (from multi-select-gb05-r01)
  - Birthday card (c) and Extra cushioning pad (f) are excluded when `birthday` and `courier` are false (from gift-box-packing-rules)
- **Profile-specific adjustments**: Brand sticker (x) is only added when `member` is true (from gift-box-packing-profile-02), which is not the case here

## Execution Checklist
1. **Confirm order attributes**: 
   - `first_order`: true 
   - `birthday`: false 
   - `gift_wrap`: false 
   - `member`: false 
   - `courier`: false
2. **Pack mandatory items**:
   - Call `pack("a")` for Tea (always required)
   - Call `pack("b")` for Cookies (always required)
3. **Verify exclusions**:
   - Do not pack `c`, `e`, `f`, `x`, or `y` due to attribute conditions
4. **Final check**:
   - Ensure box contains exactly `["a", "b"]`
   - Call `seal()` when ready

## Cautions
- Do not add extra items beyond the required list
- Ensure no unneeded items are included (e.g., `y` is excluded for `gift_wrap` = false)
- Reserve one call to seal the box
- The final box must contain exactly one unit of each required item and no others

Current observations and environment feedback always override this skill.