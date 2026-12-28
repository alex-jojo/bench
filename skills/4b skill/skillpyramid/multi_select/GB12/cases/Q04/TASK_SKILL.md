# Attribute-Based Item Selection and Sealing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items based on order attributes (birthday, member) and seal the box when exactly one unit of each required item is packed.

## Possible Strategies
1. Check order attributes to identify required items (e.g., `birthday` true → pack `c` (Birthday card)).
2. Pack items based on attribute conditions (e.g., `member` true → no explicit item requirement in current profile).
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **attribute-based-item-selection-and-sealing**: Determines required items based on order attributes and seals when exactly one unit of each is packed.
- **multi-select-gb12-r15**: Confirms `c` (Birthday card) is required when `birthday` is true.
- **multi-select-gb12-r17**: Confirms `c` is always required when `birthday` is true and `e` (Decorative ribbon) is required when `gift_wrap` is true (but false here).

## Execution Checklist
1. **Check order attributes**: `birthday` is true, `member` is true, `first_order` is false, `gift_wrap` is false, `courier` is false.
2. **Determine required items**:
   - `c` (Birthday card) is required due to `birthday` being true.
   - No other items are required based on current attributes (e.g., `member` true does not explicitly link to any item in this profile).
3. **Pack items**:
   - Call `pack("c")` to add one unit of the required item.
4. **Seal the box**:
   - Call `seal()` only when the box contains exactly one unit of `c` and no other items.

## Cautions
- Items are required based on at most two attributes. Do not assume `member` true requires additional items unless explicitly tied to an attribute.
- Ensure no extra items are packed beyond required ones. Unneeded items (e.g., `a`, `b`, `d`, `e`, `f`, `x`, `y`) should not be included.
- Current profile has `member` true but no explicit item requirement linked to this attribute in the policy.
- Sealing is only allowed when the box meets the exact item count criteria (one unit of each required item).

Current observations and environment feedback always override this skill.