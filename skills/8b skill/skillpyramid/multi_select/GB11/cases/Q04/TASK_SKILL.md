# Conditional Gift Box Packing Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic for Profile-21, determining required items based on `birthday` and `member` attributes while adhering to the fixed packing policy.

## Possible Strategies
1. Use `conditional-item-inclusion` for base rules
2. Add unique rules for `first_order` when applicable
3. Exclude items not required by any attribute
4. Seal only when the box contains exactly the required items

## Retrieved Lessons
- **conditional-item-inclusion**: 
  - `birthday` → pack `c` (Birthday card)
  - `member` → pack `b` (Cookies) and `a` (Tea)
- **multi-select-gb11-r03**: 
  - Exclude `y` (Coaster) from the box
  - `member` → exclude `a` (Tea) if conflicting
- **multi-select-gb11-r12**: 
  - Add unique rule for `first_order` when true
  - Assume `conditional-item-inclusion` handles base rules

## Execution Checklist
1. **Check order attributes**: 
   - `birthday` is true → pack `c`
   - `member` is true → pack `b` and `a`
   - `first_order` is false → skip unique rule
   - `gift_wrap` and `courier` are false → no additional items
2. **Pack required items**:
   - Call `pack("c")` for Birthday card
   - Call `pack("b")` for Cookies
   - Call `pack("a")` for Tea
3. **Verify exclusions**:
   - Ensure `y` (Coaster) is not packed
   - Confirm no other items are added
4. **Seal the box**:
   - Call `seal()` only after confirming exactly `a`, `b`, and `c` are present

## Cautions
- Conflicts between `member` and `conditional-item-inclusion` may require adjustment
- Assumes no overlap between attribute conditions unless explicitly stated
- Current observations and environment feedback always override this skill