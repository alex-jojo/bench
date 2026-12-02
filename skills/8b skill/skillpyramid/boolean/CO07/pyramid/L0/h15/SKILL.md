---
name: CO-co07-h15
description: |
  The observation shows that the path `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts` satisfies **condition a** (starts with `sdk/tests/payments`), which maps to the `@example/payments` team. However, the submitted label was `@example/quality`, which is incorrect. This confirms that **paths under `sdk/tests/payments`** are owned by `@example/payments`, not `@example/quality`.
---

The observation shows that the path `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts` satisfies **condition a** (starts with `sdk/tests/payments`), which maps to the `@example/payments` team. However, the submitted label was `@example/quality`, which is incorrect. This confirms that **paths under `sdk/tests/payments`** are owned by `@example/payments`, not `@example/quality`. 

**Skill:**  
Paths starting with `sdk/tests/payments/` (condition a) always map to `@example/payments`, overriding other conditions like `generated` (c) or `v1` (d). The presence of `generated` or `v1` directories does not alter this ownership.  

**Unresolved Alternative:**  
Could `generated` directories in `sdk/tests/payments` imply a different team (e.g., `@example/sdk-tooling`)? The current evidence rules this out, as condition a takes precedence. Future cases with `generated` in `sdk/tests/payments` should still map to `@example/payments`.  

**Guidance:**  
Prioritize condition a for paths under `sdk/tests/payments/`. Use `@example/payments` for such paths, regardless of nested directories or file extensions.
