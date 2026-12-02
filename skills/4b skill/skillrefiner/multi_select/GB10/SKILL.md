## Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy
- If gift_wrap is true, pack a, b, f.
- If courier is true, pack f.
- If birthday is true, pack c, e.
- If member is true, pack a, b.
- Birthday card (c) is required only when birthday is true and gift_wrap is false.
- Courier-related items (f, y) are required only when courier is true and gift_wrap is false.
- Exclude all items not explicitly required by active attributes.