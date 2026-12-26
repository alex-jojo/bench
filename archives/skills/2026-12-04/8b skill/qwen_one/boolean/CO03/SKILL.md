

Based on the trajectories provided, the team assignment seems to depend on the presence of specific directory structures and file types. Here's the inferred skill:

**Skill:**  
If the path starts with `sdk/tests/`, the team is **@example/quality**. If the path contains `generated`, `v2`, or `models` (at any depth), the team is **@example/sdk-tooling**. If the path is under `sdk/src/payments/` or `sdk/src/orders/`, the team is **@example/payments**. If none of these conditions apply and the filename ends with `.py`, the team is **@example/core**.

**Unresolved Alternatives:**  
- Paths under `sdk/tests/` with `generated` may sometimes map to `@example/core` (e.g., H10).  
- Paths under `sdk/src/payments/` with `custom` directories may map to `@example/quality` (e.g., H02, H12), but this is inconsistent with other patterns.  

**Guidance:**  
Prioritize `sdk/tests/` for quality, `generated/v2/models` for sdk-tooling, and `payments/orders` for payments. Use core as a fallback for `.py` files not matching other rules.