# Gift Box Packing Based on Order Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes (birthday, member) and pack exactly one unit of each required item before sealing the box.

## Possible Strategies
1. Identify required items using attribute-based rules from historical patterns
2. Pack exactly one unit of each required item
3. Verify no extraneous items are included
4. Seal the box with the correct contents

## Retrieved Lessons
- **Birthday card (c)** is required when `birthday == true` (from multi-select-gb11-r04 and r15)
- **Member status (true)** may influence inclusion of items, but no explicit rules exist for this profile
- **Gift wrapping (false)** excludes items requiring `gift_wrap == true`
- **First_order (false)** excludes items tied to first-time purchases

## Execution Checklist
1. **Check order attributes**: birthday=true, member=true, first_order=false, gift_wrap=false, courier=false
2. **Pack required items**:
   - [pack(c)] Include Birthday card (c) when `birthday == true`
   - Verify no other items are included (e.g., exclude y, f, x, a, b, d)
3. **Confirm box contents**: Must contain exactly one unit of item c
4. **Seal the box**: Only after verifying correct composition

## Cautions
- Assumes fixed policy; no explicit rules for member status affecting item inclusion
- No rules for courier or first_order in this profile
- Avoid including items not explicitly required by attribute conditions
- Ensure no extraneous items are added to the box

Current observations and environment feedback always override this skill.