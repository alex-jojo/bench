### Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy
Items are packed based on the order's attributes (birthday, member, first_order, gift_wrap, courier) and their inclusion is determined by these factors. For each shelf item:
- Include a (Tea) if first_order is true
- Include b (Cookies) if first_order is true
- Include d (Tasting sample) if first_order and courier are true
- Include c (Birthday card) if birthday is true
- Include e (Decorative ribbon) if gift_wrap is true or courier is true
- Include y (Coaster) only if gift_wrap is true and courier is true
- Include x (Brand sticker) only if member and birthday are both true

Seal the box only when exactly one unit of each required item is present and no other items are included.