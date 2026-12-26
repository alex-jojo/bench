# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift packing based on order attributes (birthday, member, first_order, gift_wrap, courier).

## Possible Strategies
Evaluate each shelf item against the current order attributes to determine inclusion based on the store's fixed packing policy. Items may be required based on up to two attributes.

## Retrieved Lessons
- **multi-select-gb09-r16**: Birthday and gift wrap attributes likely trigger specific items (e.g., Birthday card when birthday is true).
- **multi-select-gb09-r09**: Extra cushioning pad (f) may be required when courier is true, but this is untested for other conditions.
- **multi-select-gb09-r18**: Tea (a) and Cookies (b) are required when first_order is true, but not applicable here.
- **multi-select-gb09-r19**: Birthday card (c) is required when birthday is true. Decorative ribbon (e) may be required when gift_wrap is true, though uncertain.

## Execution Checklist
1. **Analyze order attributes**:
   - birthday: true → Include Birthday card (c).
   - gift_wrap: true → Consider Decorative ribbon (e) as required.
   - member: true → No explicit rule for member-specific items.
   - first_order: false → Exclude Tea (a) and Cookies (b) unless other rules apply.
   - courier: false → Exclude Extra cushioning pad (f).

2. **Pack required items**:
   - Use `pack("c")` for Birthday card (c).
   - Use `pack("e")` for Decorative ribbon (e) if gift_wrap is true.

3. **Avoid unneeded items**:
   - Do not pack items like a, b, d, f, x, y unless explicitly required by the current attribute combination.

4. **Seal the box**:
   - Call `seal()` only when the box contains exactly one unit of every required item (c and e) and no others.

## Cautions
- Must avoid adding items not required by the current attribute combination (e.g., a, b, d, f, x, y).
- Uncertainty exists around whether Decorative ribbon (e) is required when gift_wrap is true. Verify with additional examples if available.
- Ensure no extra copies are packed; each required item must be included exactly once.

Current observations and environment feedback always override this skill.