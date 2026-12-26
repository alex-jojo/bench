## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Explicit inclusion rules:
- **Birthday card (c)** → required if `birthday` is true
- **Decorative ribbon (e)** → required if `gift_wrap` is true
- **Tasting sample (d)** → required if `gift_wrap` is true
- **Tea (a)** and **Cookies (b)** → required if `first_order` is true
- **Extra cushioning pad (f)** → required if `first_order` is true
- **Brand sticker (x)** → required if `member` is true

### Exclusion rules:
- Exclude **coaster (y)** unless explicitly required by policy
- Exclude **birthday card (c)** if `birthday` is false
- Exclude **decorative ribbon (e)** if `gift_wrap` is false
- Exclude **tasting sample (d)** if `gift_wrap` is false
- Exclude **brand sticker (x)** if `member` is false

### Conditional dependencies:
No item is required unless its condition is explicitly met. Items not covered by these rules are never included.