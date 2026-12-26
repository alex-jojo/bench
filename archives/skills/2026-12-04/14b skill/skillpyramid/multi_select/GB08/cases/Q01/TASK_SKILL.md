# Gift Box Packing for Default Profile (No Active Flags)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift-box packing for orders where all attributes (birthday, member, first_order, gift_wrap, courier) are false, ensuring compliance with the store's fixed packing policy.

## Possible Strategies
1. Evaluate each shelf item against the packing policy using the order's attributes.
2. Pack required items exactly once, avoiding overpacking.
3. Seal the box only when all requirements are met and no extra items are present.

## Retrieved Lessons
- **multi-select-gb08-r07** confirms that items `a` (Tea) and `b` (Cookies) are required only when `first_order` is true. Since `first_order` is false here, they are not required.
- **multi-select-gb08-r19** shows that items `a` and `b` are tied to `member` status, which is false in this profile.
- **multi-select-gb08-r11** highlights that `e` (Decorative ribbon) is required only when `gift_wrap` is true, which is false here.
- **multi-select-gb08-r16** confirms that `c` (Birthday card) is required only when `birthday` is true, which is false here.
- **multi-select-gb08-r18** indicates that `e` is required for `gift_wrap`, but this is not applicable in the current profile.

## Execution Checklist
1. **Check order attributes**: Confirm that all flags (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`) are false.
2. **Evaluate item requirements**:
   - No items are required under the current profile based on retrieved skill evidence.
3. **Pack items**: Do not pack any items, as none are required.
4. **Seal the box**: Call `seal()` when the box is confirmed to contain exactly zero required items (i.e., empty).

## Cautions
- Assumes no implicit requirements exist when all attributes are false. If the packing policy includes defaults, this may need revision.
- Avoid packing any items, as even unneeded items (e.g., `c`, `e`) may cause task failure.
- Ensure `seal()` is called only after confirming the box is empty and all requirements are met.

Current observations and environment feedback always override this skill.