---
name: CO-co04-h08
description: |
  The path `sdk/tests/orders/v1/generated/models/test_dispatch.py` meets **condition b** (starts with `sdk/tests/`), which maps to the **@example/quality** team. The submitted label `@example/sdk-tooling` was incorrect.
---

The path `sdk/tests/orders/v1/generated/models/test_dispatch.py` meets **condition b** (starts with `sdk/tests/`), which maps to the **@example/quality** team. The submitted label `@example/sdk-tooling` was incorrect. 

**Skill Induction:**  
Observations show that paths starting with `sdk/tests/` (condition b) are assigned to `@example/quality`. The presence of `generated` (condition c) or `models` (condition e) in the path does not override this rule since condition b is evaluated first. This rules out the possibility that `@example/sdk-tooling` is the default for such paths. Future cases with `sdk/tests/` prefixes should default to `@example/quality` unless another condition (e.g., `generated`/`models`) explicitly applies.
