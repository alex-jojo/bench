# Gift Box Packing for Profile with Birthday and Membership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to the store's fixed policy for customers with birthday = true and member = true, ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Identify required items based on profile attributes using observed rules from historical attempts.
2. Pack each required item exactly once, avoiding unneeded items.
3. Seal the box only after confirming all required items are present with no extras.

## Retrieved Lessons
- **multi-select-gb08-r16**: Confirmed that `c` (Birthday card) is required when `birthday` is true.
- **multi-select-gb08-r19**: Identified that `a` (Tea) and `b` (Cookies) are included when `member` is true, and `d` (Tasting sample) is included when `courier` is false.
- **multi-select-gb08-r07**: Suggested that items should be packed based on explicit attribute requirements, avoiding assumptions about untested combinations.

## Execution Checklist
1. Confirm `birthday` is true → include `c` (Birthday card).
2. Confirm `member` is true → include `a` (Tea) and `b` (Cookies).
3. Confirm `courier` is false → include `d` (Tasting sample).
4. Avoid packing any other items (e.g., `e`, `f`, `x`, `y`).
5. Pack each required item exactly once using `pack(item)`.
6. Seal the box with `seal()` only after all required items are packed and no extras are present.

## Cautions
- Do not assume items are required unless explicitly supported by historical evidence.
- Avoid adding extra copies of items (e.g., multiple `a` or `b`).
- Ensure `seal()` is called only after all required items are present and no unneeded items are included.
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.