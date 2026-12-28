# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the order and seal the box when no attributes are active.

## Possible Strategies
- Check order attributes to determine required items.
- Pack exactly one unit of each required item.
- Seal the box only after confirming it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- When no attributes are true, no items are required (attribute-driven-gift-packing-policy).
- Profile-specific rules (e.g., multi-select-gb08-r14) apply only when relevant attributes are true.

## Execution Checklist
1. Check order attributes: `birthday`, `member`, `first_order`, `gift_wrap`, `courier`.
2. Confirm all attributes are false (as in this profile).
3. Pack no items (no required items when none of the attributes are true).
4. Seal the box after confirming it contains exactly one unit of each required item (none in this case).

## Cautions
- This policy assumes no attributes are true. If any attributes are true, different items may be required based on profile-specific rules.
- The sealed box must contain exactly one unit of each required item and no others. Packing unneeded items or extra copies results in a failed task.
- Current observations and environment feedback always override this skill.