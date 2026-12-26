# Gift-Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items based on order attributes and store policy, then pack and seal the box with exactly one unit of each required item.

## Possible Strategies
Evaluate each shelf item against order attributes using profile-specific rules. Pack only items confirmed as required by the policy, and seal when all required items are included with no extras.

## Retrieved Lessons
- **multi-select-gb04-r14** confirms that items like `c` (Birthday card) and `e` (Decorative ribbon) are conditionally required based on `birthday` and `gift_wrap` flags.
- **multi-select-gb04-r10** establishes that `a` (Tea) and `b` (Cookies) are required when `first_order` is true.
- **multi-select-gb04-r02** emphasizes verifying item requirements through reward feedback and avoiding unconfirmed inclusions.

## Execution Checklist
1. Check order attributes: `birthday`, `gift_wrap`, `first_order`, `member`, `courier`.
2. For each shelf item, determine if it is required based on up to two order attributes (e.g., `a` and `b` when `first_order` is true).
3. Pack each required item exactly once using `pack(item)`.
4. Ensure no unneeded items are included (e.g., `d`, `f`, `x`, `y` unless explicitly required).
5. Call `seal()` only when the box contains exactly one unit of every required item and no others.

## Cautions
- Do not assume item requirements based on item names (e.g., `c` is not required when `birthday` is false).
- Avoid sealing until all required items are confirmed and no extras are present.
- If no items are required (e.g., all attributes are false), seal the empty box directly.

Current observations and environment feedback always override this skill.