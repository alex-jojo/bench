# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box using conditional rules tied to order attributes like gift wrapping and customer status.

## Possible Strategies
1. **Evaluate gift_wrap attribute**: Since gift_wrap is true, apply rules for wrapped gifts.
2. **Identify required items**:
   - Always include `e` (Decorative ribbon) for gift wrapping
   - Include `d` (Tasting sample) when gift_wrap is true (confirmed in R12/R16)
   - Avoid `a`, `b`, `f`, `x`, `y` due to attribute mismatches (first_order=false, member=false, courier=false)
3. **Pack exactly one unit** of each required item
4. **Seal the box** after confirming no extras

## Retrieved Lessons
- From R10/R12/R16: When gift_wrap=true, `e` (ribbon) is always required
- From R12: `d` (tasting sample) is included with gift_wrap=true
- From R02: `f` (padding) is required with courier=true (not applicable here)
- From R06: `c` (birthday card) is only needed with birthday=true (not applicable here)

## Execution Checklist
- **Verify gift_wrap=true** (current order attribute)
- **Pack `e` (Decorative ribbon)`** - Required for gift wrapping
- **Pack `d` (Tasting sample)`** - Included in gift wrap scenarios
- **Avoid `a`, `b`, `f`, `x`, `y`** - No attributes trigger their inclusion
- **Seal** only after confirming exactly `d` and `e` are present

## Cautions
- No evidence supports including `a`, `b`, or `f` with gift_wrap=true and other attributes false
- Ensure no extras are added - only `d` and `e` should be in the box
- Reserve one call to seal the box after confirming correct items

Current observations and environment feedback always override this skill.