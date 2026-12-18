# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to pack based on order attributes like birthday, member, and first_order, then pack exactly one unit of each required item before sealing.

## Possible Strategies
1. Check order attributes to identify required items
2. Pack exactly one unit of each required item
3. Verify no unneeded items are included
4. Seal the box with the correct contents

## Retrieved Lessons
- **Conditional Item Inclusion**: 
  - Pack `c` (Birthday card) if `birthday` is true
  - Pack `a` (Tea) and `b` (Cookies) if `first_order` or `member` is true
  - Exclude `e` (Decorative ribbon) when `gift_wrap` is false
  - Never include `x` (Brand sticker) or `y` (Coaster)

## Execution Checklist
1. **Check order attributes**: birthday=true, first_order=true, member=true, gift_wrap=false
2. **Pack required items**:
   - `c` (Birthday card) - required for birthday
   - `a` (Tea) - required for first_order
   - `b` (Cookies) - required for first_order
3. **Verify exclusions**:
   - Do not pack `e`, `f`, `x`, or `y` (no conditions met)
4. **Seal the box** after confirming exactly `a`, `b`, and `c` are present

## Cautions
- Assumes fixed policy: only items with confirmed conditions are included
- No extra copies allowed - each item packed exactly once
- Seal only when box contains exactly the required items
- Current observation shows gift_wrap=false, so no ribbon or cushioning pad needed

Current observations and environment feedback always override this skill.