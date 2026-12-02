# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs exactly one unit of each required shelf item for a gift wrapping order based on attribute conditions and seals the box.

## Possible Strategies
1. Evaluate order attributes (gift_wrap=true, others false)
2. Identify required items using conditional logic from the core skill
3. Pack one unit of each required item
4. Seal the box with no extra items

## Retrieved Lessons
- **conditional-item-inclusion**: When `gift_wrap` is true, include:
  - `a` (Tea)
  - `b` (Cookies)
  - `e` (Decorative ribbon)
  - `f` (Extra cushioning pad)
- **multi-select-gb10-r15**: Exclude `x` (Brand sticker) and `y` (Coaster) when `gift_wrap` is true
- **multi-select-gb10-r18**: Confirm `e` (Ribbon) is included for gift wrapping

## Execution Checklist
- **Verify order attributes**: Confirm `gift_wrap` is true and other attributes are false
- **Determine required items**: Must include `a`, `b`, `e`, `f` (from conditional rules)
- **Pack items**: 
  - Call `pack("a")`
  - Call `pack("b")`
  - Call `pack("e")`
  - Call `pack("f")`
- **Seal box**: Call `seal()` only after confirming the box contains exactly these four items

## Cautions
- Do not include `x` (Brand sticker) or `y` (Coaster) when `gift_wrap` is true
- Ensure no extra items are added beyond the required list
- Sealing fails if any required item is missing or extra items are present
- Reserve one call to seal (total 12 calls available)

Current observations and environment feedback always override this skill.