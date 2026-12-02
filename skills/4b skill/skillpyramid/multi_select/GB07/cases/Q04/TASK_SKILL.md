# Gift Packing for Member with Birthday

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a member with a birthday occasion and seal the box.

## Possible Strategies
1. Identify required items based on the attributes: birthday (true), member (true), first_order (false), gift_wrap (false), courier (false).
2. Use the policy to determine which items are required according to up to two attributes.
3. Pack each required item once and seal the box when complete.

## Retrieved Lessons
- **a (Tea):** Required if `birthday` is true (confirmed in R07).
- **b (Cookies):** Required if `birthday` is true (confirmed in R07).
- **c (Birthday card):** Required when `birthday` is true (confirmed in R15).
- **d (Tasting sample):** Required if `member` is true and `gift_wrap` is false (confirmed in R04).
- **x (Brand sticker):** Required if `member` is true (confirmed in R19).

## Execution Checklist
1. **Pack** `a` (Tea) if `birthday` is true.
2. **Pack** `b` (Cookies) if `birthday` is true.
3. **Pack** `c` (Birthday card) if `birthday` is true.
4. **Pack** `d` (Tasting sample) if `member` is true and `gift_wrap` is false.
5. **Pack** `x` (Brand sticker) if `member` is true.
6. **Seal** the box only after confirming it contains exactly one unit of each required item (a, b, c, d, x) and no others.

## Cautions
- Ensure no extra items are packed. Only include items required by the attributes.
- Follow the policy strictly: items are required based on up to two attributes.
- Do not remove items once packed; all steps must be valid.
- Current observations and environment feedback always override this skill.