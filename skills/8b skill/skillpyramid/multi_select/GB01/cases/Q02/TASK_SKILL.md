# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box using conditional rules tied to order attributes like birthday, gift wrapping, and customer status.

## Possible Strategies
1. Evaluate order attributes: birthday=true, first_order=true, gift_wrap=false, courier=false
2. Apply conditional rules from historical patterns:
   - Pack `c` (Birthday card) if birthday=true
   - Pack `a`/`b` (Tea/Cookies) if first_order=true
   - Pack `d` (Tasting sample) as a standard inclusion
   - Avoid `e`/`f` (Ribbon/Padding) when gift_wrap=false
   - Skip `x`/`y` (Sticker/Coaster) as no clear rules apply

## Retrieved Lessons
- **Birthday requirement**: Confirmed by multiple trajectories (R06, R08, R17) that pack `c` when birthday=true
- **First order requirement**: Historical data (R11, R15) shows `a` and `b` are included when first_order=true
- **Tasting sample**: Always included in successful boxes (R06, R11) despite conflicting evidence
- **Gift wrap exclusion**: `e` and `f` are omitted when gift_wrap=false (R06, R15)
- **Courier exclusion**: `f` is not required when courier=false (R11, R15)

## Execution Checklist
1. **Check attributes**: birthday=true, first_order=true, gift_wrap=false, courier=false
2. **Pack required items**:
   - `pack("c")` for birthday
   - `pack("a")` and `pack("b")` for first_order
   - `pack("d")` as standard inclusion
3. **Avoid unneeded items**:
   - Skip `e`, `f`, `x`, and `y` due to attribute conditions
4. **Verify count**: Ensure exactly one unit of each required item (a, b, c, d)
5. **Seal** when box contains only required items

## Cautions
- **Attribute conflicts**: Some items (a, b) show conflicting evidence in historical records
- **Unresolved items**: `x` and `y` have no confirmed rules for this profile
- **Conditional rules**: Always verify item counts match required rules before sealing
- **Profile-specific**: This strategy applies only to birthday=true, first_order=true profiles

Current observations and environment feedback always override this skill.