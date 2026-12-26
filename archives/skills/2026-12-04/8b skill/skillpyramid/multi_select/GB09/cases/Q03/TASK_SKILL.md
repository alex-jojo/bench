# Gift Box Packing Rules Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift wrapping based on order attributes, pack exactly one unit of each required item, and seal the box following fixed packing policies.

## Possible Strategies
1. Analyze order attributes to identify required items
2. Pack exactly one unit of each required item
3. Seal the box when it contains only required items

## Retrieved Lessons
- **Birthday (true):** Always include item `c` (Birthday card)
- **First order (true):** Include items `a` (Tea) and `d` (Tasting sample)
- **Member (true):** Include item `b` (Cookies)
- **Gift wrap (false):** Exclude items `e` (Decorative ribbon) and `y` (Coaster)
- **Courier (false):** Exclude item `f` (Extra cushioning pad)
- **Never required:** Item `x` (Brand sticker)

## Execution Checklist
1. **Check order attributes:**
   - birthday: true → Include `c`
   - first_order: true → Include `a` and `d`
   - member: true → Include `b`
   - gift_wrap: false → Exclude `e` and `y`
   - courier: false → Exclude `f`

2. **Pack required items in any order:**
   - Call `pack("c")` for Birthday card
   - Call `pack("a")` for Tea
   - Call `pack("d")` for Tasting sample
   - Call `pack("b")` for Cookies

3. **Verify box contents:**
   - Ensure box contains exactly [`c`, `a`, `d`, `b`] with no duplicates or omissions

4. **Seal the box:**
   - Call `seal()` only after confirming correct contents

## Cautions
- Do not include item `x` (Brand sticker) as it is never required
- Exclude items `e` and `y` when gift_wrap is false
- Exclude item `f` when courier is false
- Verify box contents before sealing to avoid incorrect final boxes
- Use exactly one `seal()` call after all required items are packed

Current observations and environment feedback always override this skill.