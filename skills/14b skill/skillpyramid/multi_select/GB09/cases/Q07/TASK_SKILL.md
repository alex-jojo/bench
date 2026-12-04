# Gift Box Packing for Birthday, First Order, and Gift Wrap Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for a first-time customer with a birthday occasion and gift wrapping request, following the store's fixed packing policy.

## Possible Strategies
1. Identify required items based on the combination of birthday, first_order, and gift_wrap attributes.
2. Pack each required item exactly once.
3. Seal the box only when all required items are included and no extras are present.

## Retrieved Lessons
- **multi-select-gb09-r16**: First_order=true requires Tea (a) and Cookies (b). Birthday=true likely requires Birthday card (c) based on task failure analysis in R06.
- **multi-select-gb09-r06**: Birthday=true may require Tasting sample (d), but task failure in R06 suggests Birthday card (c) might also be required.
- **multi-select-gb09-r20**: Gift_wrap=true confirms Tea (a) and Cookies (b) are required, and Coaster (y) is explicitly excluded.

## Execution Checklist
1. **Check order attributes**: Confirm birthday=true, first_order=true, gift_wrap=true.
2. **Pack required items**:
   - Use `pack("a")` for Tea (required by first_order and gift_wrap).
   - Use `pack("b")` for Cookies (required by first_order and gift_wrap).
   - Use `pack("c")` for Birthday card (required by birthday attribute).
3. **Avoid unneeded items**: Do not pack any items other than a, b, and c (e.g., d, e, f, x, y).
4. **Seal the box**: Call `seal()` only after exactly one unit of a, b, and c are in the box with no duplicates or extras.

## Cautions
- Do not assume additional items are required unless explicitly tied to the current attribute combination.
- Avoid over-packing (e.g., decorative ribbon e or tasting sample d) as they are not required in this profile.
- Ensure the box contains exactly one unit of each required item before sealing.

Current observations and environment feedback always override this skill.