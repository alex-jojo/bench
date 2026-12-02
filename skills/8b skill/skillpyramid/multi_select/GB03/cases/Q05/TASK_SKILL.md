# Gift Wrap Box Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a gift box with exactly one unit of each required item when gift wrapping is requested, following the fixed packing policy.

## Possible Strategies
1. Identify required items based on gift_wrap attribute
2. Pack exactly one unit of each required item
3. Verify no unneeded items are included
4. Reserve final call for sealing

## Retrieved Lessons
- **multi-select-gb03-r08**: When gift_wrap is true, require items a (Tea), b (Cookies), and f (Extra cushioning pad)
- **attribute-driven-item-inclusion**: Core items a and b are always required; conditional items must align with attribute combinations
- **multi-select-gb03-r09**: Items like e (Decorative ribbon) may have conditional requirements but are not confirmed for this profile

## Execution Checklist
1. **Check gift_wrap status**: Confirm gift_wrap is true (current profile requirement)
2. **Pack required items**:
   - Call `pack("a")` for Tea (always required)
   - Call `pack("b")` for Cookies (always required)
   - Call `pack("f")` for Extra cushioning pad (required when gift_wrap is true)
3. **Verify no extras**: Ensure no additional items (e.g., c, d, e, x, y) are packed
4. **Seal the box**: Call `seal()` only when box contains exactly [a, b, f]

## Cautions
- Do not pack items not explicitly required by the current profile
- Verify all required items are included before sealing
- This framework assumes the fixed policy from multi-select-gb03-r08 applies to this profile
- No command execution possible without action space

Current observations and environment feedback always override this skill.