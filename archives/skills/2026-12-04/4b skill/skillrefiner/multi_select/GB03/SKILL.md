## Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy
- If gift_wrap is true, pack a (Tea), b (Cookies), e (Ribbon), and f (Extra cushioning pad)
- If courier is true, pack d (Tasting sample)
- If birthday is true, pack c (Birthday card)
- If first_order is true, pack a (Tea), b (Cookies), and d (Tasting sample)
- If member and first_order are true, pack a (Tea) and b (Cookies)

### Guardrails
- Only items required by the current order attributes may be packed. Do not include items not explicitly mandated by the policy.