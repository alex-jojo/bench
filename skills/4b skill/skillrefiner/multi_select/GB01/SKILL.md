## Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy rules
- If courier is true → pack f
- If first_order is true → pack a/b
- If birthday is true → pack c
- If gift_wrap is true → pack e/d
- If member is true → pack b/f
- Exclude all other items unless explicitly required by active attribute combinations
- Always verify that all required items are included for active attribute combinations (e.g., courier + first_order)
- Never pack items not confirmed as required by the policy