# Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy rules
- If gift_wrap is true, pack e (Decorative ribbon)
- If first_order is true, pack a (Tea) and b (Cookies)
- If courier is true, pack a (Tea), b (Cookies), d (Tasting sample), and f (Extra cushioning pad)
- If birthday is true, pack c (Birthday card)

### Guardrails
- Only pack items explicitly required by attribute combinations
- Ensure sealed box contains exactly one unit of each required item and no extras