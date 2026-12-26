# Birthday & Member Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Handle gift box packing for orders where `birthday: true` and `member: true`, ensuring compliance with the store's fixed packing policy and attribute-based item requirements.

## Possible Strategies
1. **Birthday-specific inclusions**: Prioritize items explicitly tied to `birthday: true` (e.g., `c` Birthday card).
2. **Member-specific inclusions**: Consider items that may be required due to `member: true` (e.g., `x` Brand sticker, though evidence is conflicting).
3. **Avoid non-birthday items**: Exclude items like `e` (Decorative ribbon) or `y` (Coaster) unless explicitly required by policy.
4. **Use retrieved patterns**: Leverage historical patterns from similar profiles (e.g., R04, R01) to infer required items.

## Retrieved Lessons
- **standard-non-birthday-gift-box-packing**: Baseline for non-birthday orders, but this case involves `birthday: true`, so its exclusion rules (e.g., no `c`) do not apply.
- **multi-select-gb11-r04**: Confirms `c` (Birthday card) is **not** required when `birthday: false`, but this case has `birthday: true`—suggesting `c` may be required.
- **multi-select-gb11-r01**: Shows `x` (Brand sticker) is **not** required even with `member: true`, implying `x` may be optional here.
- **multi-select-gb11-r08**: Links `d` (Tasting sample) to `first_order: true`, but this case has `first_order: false`, so `d` is likely not required.

## Execution Checklist
1. **Check order attributes**: Confirm `birthday: true` and `member: true`.
2. **Evaluate item requirements**:
   - **Include `c` (Birthday card)**: Likely required due to `birthday: true` (contrary to non-birthday rules).
   - **Exclude `x` (Brand sticker)**: No evidence of requirement despite `member: true` (per R01).
   - **Exclude non-birthday items**: Avoid `e`, `y`, `d` unless explicitly required by policy.
3. **Pack items**: Use `pack(item)` for each required item (e.g., `c`).
4. **Seal the box**: Call `seal()` only when exactly one unit of every required item is present and no unneeded items are included.

## Cautions
- **Uncertainty in `c` inclusion**: While `birthday: true` suggests `c` is required, no explicit rule confirms this. Verify against policy if available.
- **Member-specific items**: No clear evidence links `member: true` to any required item in this context (e.g., `x` is excluded in R01).
- **Avoid overpacking**: Do not assume items like `a`, `b`, or `d` are required unless explicitly tied to attributes (e.g., `first_order: true`).
- **Policy reliance**: Final decisions must align with the store's fixed packing policy, not just historical patterns.

Current observations and environment feedback always override this skill.