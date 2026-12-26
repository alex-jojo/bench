# Gift Box Packing for Birthday, Member, and First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for an order with birthday: true, member: true, first_order: true, and seal the box when all required items are included.

## Possible Strategies
1. **Identify required items** based on the order attributes:
   - **c (Birthday card)**: Required when `birthday` is true.
   - **a (Tea)** and **b (Cookies)**: Required when `member` is true and `first_order` is true.
   - **f (Extra cushioning pad)**: Required when `first_order` is true.
2. **Pack** each required item exactly once.
3. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Gift Box Packing Policy Framework**: Confirms that items are required based on explicit attribute conditions (e.g., `birthday`, `member`, `first_order`).
- **Multi-Select GB12-R19**: Validates that `a`, `b`, and `f` are required when `member` is true and `first_order` is true.
- **Gift Box Packing Policy**: Ensures sealing occurs only after all required items are packed without extras.

## Execution Checklist
- **Check attributes**: Confirm `birthday` is true, `member` is true, and `first_order` is true.
- **Pack items**:
  - Call `pack("c")` for the birthday card.
  - Call `pack("a")` and `pack("b")` for tea and cookies (required for member and first_order).
  - Call `pack("f")` for the extra cushioning pad (required for first_order).
- **Verify box contents**: Ensure the box contains exactly one unit of each required item (c, a, b, f) and no others.
- **Seal the box**: Call `seal()` only after confirming the box meets the criteria.

## Cautions
- **Avoid extra items**: Do not pack items like `d` (Tasting sample), `e` (Decorative ribbon), `x` (Brand sticker), or `y` (Coaster) unless explicitly required by attributes.
- **Confirm sealing conditions**: Sealing is only allowed when the box contains exactly one unit of each required item and no extras.
- **Use available tools**: Only use `pack(item)` and `seal()` as per the action space. Do not invent commands or actions not listed.

Current observations and environment feedback always override this skill.