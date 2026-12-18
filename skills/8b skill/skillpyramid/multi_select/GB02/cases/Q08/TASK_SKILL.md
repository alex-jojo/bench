# Gift Box Packing for Birthday Orders

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion rules for birthday orders, leveraging shared logic for core item selection.

## Possible Strategies
1. Check if birthday is true (always required for this profile)
2. Include birthday card (c) when birthday is true
3. Add decorative ribbon (e) for visual enhancement if gift_wrap is true
4. Add cushioning pad (f) for item protection if gift_wrap is true
5. Verify no extra items are included

## Retrieved Lessons
- **Birthday card (c):** Required when `birthday` is true (confirmed in R09 and R01)
- **Decorative ribbon (e):** Required when `gift_wrap` is true (from conditional-item-inclusion)
- **Cushioning pad (f):** Required when `gift_wrap` is true (from conditional-item-inclusion)
- **Tea (a) and Cookies (b):** Only required if `first_order` or `member` is true (not applicable here)
- **Exclude items d, x, y:** Not required for this profile based on historical records

## Execution Checklist
- [ ] Check `birthday` flag status (must be true for this profile)
- [ ] Pack **c** (Birthday card) - required for birthday orders
- [ ] If `gift_wrap` is true, pack **e** (Decorative ribbon) and **f** (Extra cushioning pad)
- [ ] Ensure no extra items are included (e.g., a, b, d, x, y)
- [ ] Call `seal()` when box contains exactly the required items

## Cautions
- Assumes birthday card is always required for birthday orders
- Does not include items like a, b, d, x, y unless explicitly required by other attributes
- Verify `gift_wrap` status before adding e and f
- Reserve one call to finish with `seal()`

Current observations and environment feedback always override this skill.