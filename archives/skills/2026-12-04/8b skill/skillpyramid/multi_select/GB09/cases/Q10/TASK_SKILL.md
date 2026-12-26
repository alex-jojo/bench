# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes and seal the box.

## Possible Strategies
1. Use attribute-based rules to identify required items
2. Pack one unit of each required item
3. Seal the box when all required items are included

## Retrieved Lessons
- **Courier requirement**: Pack item `f` (Extra cushioning pad) when `courier` is true (from pack-f-if-courier)
- **Member requirement**: Pack items `a` (Tea) and `b` (Cookies) when `member` is true (from multi-select-gb09-r02)
- **Birthday requirement**: Pack item `c` (Birthday card) when `birthday` is true (from multi-select-gb09-r02)
- **Courier-specific item**: Pack item `d` (Tasting sample) when `courier` is true (from multi-select-gb09-r06)

## Execution Checklist
1. **Check attributes**: birthday=true, courier=true, member=true
2. **Pack required items**:
   - Pack `a` (Tea) - member is true
   - Pack `b` (Cookies) - member is true
   - Pack `c` (Birthday card) - birthday is true
   - Pack `d` (Tasting sample) - courier is true
   - Pack `f` (Extra cushioning pad) - courier is true
3. **Verify box contents**:
   - Ensure exactly one unit of each required item
   - No unneeded items (e.g., `e`, `x`, `y`)
4. **Seal the box**:
   - Call `seal()` when all required items are included
   - Reserve one call for sealing (total 12 calls allowed)

## Cautions
- Do not add items beyond those specified by the fixed packing policy
- Verify all required items are included before sealing
- Avoid adding extra units of any item
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.