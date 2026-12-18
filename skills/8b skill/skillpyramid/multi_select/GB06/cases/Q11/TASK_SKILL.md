# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to include in a gift box based on order attributes like `birthday`, `gift_wrap`, `first_order`, `member`, and `courier`, then pack and seal the box.

## Possible Strategies
1. **Verify order attributes**: Confirm `gift_wrap=true`, `member=true`, `courier=true` from the current profile.
2. **Apply packing rules**:
   - Include **Decorative ribbon (e)** due to `gift_wrap=true`.
   - Include **Tasting sample (d)** due to `member=true`.
   - Include **Cookies (b)** due to `gift_wrap=true`.
   - Include **Tea (a)** due to `member=true`.
   - Include **Extra cushioning pad (f)** due to `courier=true`.
   - Include **Brand sticker (x)** due to `member=true`.
   - **Exclude Coaster (y)** as its inclusion condition is unresolved.
3. **Execute pack operations**: Call `pack(item)` for each required item (e, d, b, a, f, x).
4. **Seal the box**: Call `seal()` after confirming exactly one unit of each required item.

## Retrieved Lessons
- **Gift-wrap dependency**: Decorative ribbon (e) is always required when `gift_wrap=true`.
- **Member benefits**: Tasting sample (d) and Brand sticker (x) are required for members.
- **Courier requirement**: Extra cushioning pad (f) is needed for courier deliveries.
- **Avoid uncertainty**: Coaster (y) is excluded due to ambiguous inclusion rules.

## Execution Checklist
- **Confirm attributes**: Verify `gift_wrap=true`, `member=true`, `courier=true` in the order.
- **Pack items**: Use `pack(e)`, `pack(d)`, `pack(b)`, `pack(a)`, `pack(f)`, `pack(x)` in any order.
- **Validate box**: Ensure the box contains only the six required items with one unit each.
- **Seal box**: Call `seal()` with 1 call remaining (reserve 1 call for sealing).

## Cautions
- **No extra items**: Avoid adding unneeded items like `y` even if steps are rewarded.
- **Attribute overlap**: Some items (e.g., `a`, `b`) may be required by multiple attributes.
- **Uncertain conditions**: Coaster (y) may depend on untested attributes; exclude it by default.

Current observations and environment feedback always override this skill.