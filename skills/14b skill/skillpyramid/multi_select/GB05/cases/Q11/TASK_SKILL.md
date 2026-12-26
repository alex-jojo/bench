# Gift Box Packing Policy (Profile-22)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required based on the order's attributes (courier, gift_wrap, member) and pack exactly one unit of each required item before sealing.

## Possible Strategies
1. Evaluate each shelf item against the order's attributes using profile-specific rules derived from historical data.
2. Prioritize items confirmed as required by multiple historical examples (e.g., Tea and Cookies for member=true).
3. Avoid items explicitly ruled out by historical evidence (e.g., Birthday card when birthday=false).

## Retrieved Lessons
- **multi-select-gb05-r15** confirms that `d (Tasting sample)` is required when `courier=true`, and `x (Brand sticker)` is excluded when `gift_wrap=false`. Since `gift_wrap=true` in this case, `x` remains unconfirmed.
- **multi-select-gb05-r17** establishes that `a (Tea)` and `b (Cookies)` are required when `member=true`, which aligns with this order's attributes.
- **multi-select-gb05-r10** asserts that `a` and `b` are always required, reinforcing their inclusion regardless of other factors.

## Execution Checklist
1. **Check order attributes**: Confirm `member=true`, `courier=true`, and `gift_wrap=true`.
2. **Pack required items**:
   - `a (Tea)` and `b (Cookies)` (required by member=true).
   - `d (Tasting sample)` (required by courier=true).
3. **Avoid unneeded items**:
   - Exclude `c (Birthday card)` (birthday=false).
   - Exclude `e (Decorative ribbon)` (no evidence of requirement when gift_wrap=true).
   - Exclude `x (Brand sticker)` (no explicit rule for gift_wrap=true).
4. **Seal the box** only when exactly one unit of `a`, `b`, and `d` is present, with no other items.

## Cautions
- Do not assume item relevance based on names (e.g., "gift wrap" does not automatically require decorative items).
- Verify attribute-driven rules strictly; historical data shows that assumptions about item requirements can lead to failed seals.
- If uncertain about an item's requirement, omit it to avoid reward penalties for extraneous items.

Current observations and environment feedback always override this skill.