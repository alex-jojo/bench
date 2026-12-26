## Gift-box packing

### Applicability rules
Use the instance's recorded evidence.

### Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Policy

1. **Gift wrapping conditions**: If gift_wrap is true, include e (Decorative ribbon) and f (Extra cushioning pad). Exclude e when gift_wrap is false.
2. **First-order conditions**: If first_order is true, include a (Tea) and b (Cookies). Exclude these items if first_order is false.
3. **Birthday condition**: If birthday is true, include c (Birthday card) regardless of other attributes.
4. **Courier condition**: If courier is true, include a (Tea), b (Cookies), and f (Extra cushioning pad).
5. **Exclusions**: Never include d (Tasting sample), x (Brand sticker), or y (Coaster) unless explicitly required by attributes.
6. **Exact counts**: Only include items specified by active attributes; no extras or omissions.