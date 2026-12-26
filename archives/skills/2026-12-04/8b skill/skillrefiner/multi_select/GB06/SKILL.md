## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Rules

1. If `first_order` is true, always pack `a` (Tea), `b` (Cookies), and `d` (Tasting sample) regardless of other attributes.
2. If `gift_wrap` is true, pack `e` (Decorative ribbon), `a` (Tea), and `b` (Cookies);
3. If `birthday` is true, pack `c` (Birthday card) and `e` (Decorative ribbon);
4. If `courier` is true, pack `f` (Extra cushioning pad);
5. If `member` is true, pack `a` (Tea) and `b` (Cookies);
6. **Never** pack items without verifying all documented attribute dependencies (e.g., `c` requires `birthday=true` AND `gift_wrap=true`).

### Guardrails

- Only include `a`, `b`, and `d` when explicitly tied to `first_order` or `member` attributes.
- `e` (ribbon) is required only when `gift_wrap` is true.
- `f` (cushioning) is required only when `courier` is true.
- `c` (birthday card) is required only when `birthday` and `gift_wrap` are both true.