# Gift Box Packing with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a gift wrap order and seal the box based on conditional item inclusion rules.

## Possible Strategies
1. Identify required items based on `gift_wrap=true` and other order attributes.
2. Pack exactly one unit of each required item using `pack(item)`.
3. Seal the box only when it contains exactly the required items.

## Retrieved Lessons
- **Item e (Decorative ribbon)**: Required when `gift_wrap` is true (confirmed in R13 and R07). 
- **Items a (Tea) and b (Cookies)**: May be included for gift wrap orders, but their inclusion is uncertain without additional attributes like `birthday` or `first_order`.
- **Items c, d, f, x, y**: Not required for `gift_wrap=true` based on current evidence.

## Execution Checklist
- **Check `gift_wrap` status**: Confirm `gift_wrap` is true (current observation: `gift_wrap=true`).
- **Pack required items**:
  - Call `pack("e")` to include the decorative ribbon (mandatory for gift wrap).
  - Consider `pack("a")` and `pack("b")` only if additional attributes like `birthday` or `first_order` are true (not applicable here).
- **Verify no extras**: Ensure no unneeded items (e.g., `d`, `f`, `x`, `y`) are included.
- **Seal the box**: Call `seal()` only when the box contains exactly the required items (no omissions or extras).

## Cautions
- **Avoid overpacking**: Do not include items like `a`, `b`, or `f` unless their conditions are explicitly met.
- **No default items**: Items are only required based on the specified attributes (e.g., `gift_wrap=true`).
- **Seal only once**: Reserve one call to `seal()` and ensure the box contains exactly the required items before finalizing.

Current observations and environment feedback always override this skill.