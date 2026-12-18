# Gift Box Packing Rules for Courier and Gift Wrap Orders

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic to pack items based on `gift_wrap: true` and `courier: true` attributes using reusable conditional rules.

## Possible Strategies
1. Identify required items based on `gift_wrap: true` and `courier: true` attributes
2. Pack exactly one unit of each required item
3. Seal the box with no extra items

## Retrieved Lessons
- When `gift_wrap: true`, include decorative ribbon (e) as per multi-select-gb11-r10
- When `courier: true`, include tasting sample (d) and extra cushioning (f) as per multi-select-gb11-r12
- Avoid including unneeded items like birthday card (c) or coaster (y) when conditions are not met

## Execution Checklist
- Confirm `gift_wrap: true` and `courier: true` in order attributes
- Pack one unit of:
  - d (Tasting sample) for courier delivery
  - e (Decorative ribbon) for gift wrapping
  - f (Extra cushioning pad) for courier delivery
- Call seal() after confirming box contains only d, e, and f
- Ensure no other items (a, b, c, x, y) are included

## Cautions
- Do not add items beyond d, e, and f
- Verify courier and gift_wrap attributes are both true
- Reserve one call for sealing
- Avoid duplicate packing of required items

Current observations and environment feedback always override this skill.