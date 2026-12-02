# Conditional Gift Box Packing Based on Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift packing based on order attributes (birthday, member) and pack exactly one unit of each required item before sealing the box.

## Possible Strategies
1. **Attribute Evaluation**: Check `birthday`, `member`, and other order attributes to determine required items.
2. **Item Selection**:
   - Pack `a` (Tea) if `member` is true.
   - Pack `b` (Cookies) if `first_order` is false.
   - Pack `c` (Birthday card) if `birthday` is true.
   - Avoid packing other items unless explicitly required by attributes.
3. **Sealing**: Call `seal()` only after confirming the box contains exactly the required items.

## Retrieved Lessons
- **Item a (Tea)**: Required when `member` is true (confirmed in multiple trajectories).
- **Item b (Cookies)**: Required when `first_order` is false (confirmed in multiple trajectories).
- **Item c (Birthday card)**: Required only if `birthday` is true (confirmed in this case).
- **Other items**: Not required due to attribute values (`gift_wrap: false`, `courier: false`).

## Execution Checklist
- **Check Attributes**: Confirm `birthday: true`, `member: true`, `first_order: false`.
- **Pack Items**:
  - Call `pack(a)` for Tea (member is true).
  - Call `pack(b)` for Cookies (first_order is false).
  - Call `pack(c)` for Birthday card (birthday is true).
- **Seal Box**: Call `seal()` after packing all required items, ensuring no extras are included.

## Cautions
- **Avoid Overpacking**: Do not include items not explicitly tied to attributes.
- **Reserve Seal Call**: Ensure sealing occurs only after verifying exact item counts.
- **Attribute Dependencies**: Follow strict attribute combinations (e.g., `member` triggers Tea, `birthday` triggers Birthday card).

Current observations and environment feedback always override this skill.