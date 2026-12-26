## Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy
- If 'birthday' is true, pack 'c' (Birthday card)
- If 'gift_wrap' is true, pack 'e' (Decorative ribbon)
- If 'courier' is true, pack 'd' (Tasting sample), 'f' (Extra cushioning pad), and 'e' (Decorative ribbon)
- If 'first_order' is true, pack 'a' (Tea), 'b' (Cookies), and 'y' (Coaster)
- Otherwise, pack 'a' (Tea) and 'b' (Cookies) as default items

### Exclusions
- Exclude 'c' (Birthday card) when 'birthday' is false
- Exclude 'e' (Decorative ribbon) when 'gift_wrap' is false
- Exclude 'd', 'x', 'y' when no attribute requires them