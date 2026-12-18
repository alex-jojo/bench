---
name: CO-co04-h19
description: |
  The observations confirm that paths starting with `sdk/tests/` and not containing `generated`, `v2`, or `models` directories are assigned to `@example/sdk-tooling`. This aligns with the example where the path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` meets condition **b** (starts with `sdk/tests/`) and no other overriding conditions (c/d/e) are present, resulting in the correct label. However, if any of the directories `generated`, `v2`, or `models` exist in the path, condition **c/d/e** would take precedence, mapping to `@example/core`. This establishes that **condition b** directly maps to `@example/sdk-tooling` when unobscured by other rules.
---

The observations confirm that paths starting with `sdk/tests/` and not containing `generated`, `v2`, or `models` directories are assigned to `@example/sdk-tooling`. This aligns with the example where the path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` meets condition **b** (starts with `sdk/tests/`) and no other overriding conditions (c/d/e) are present, resulting in the correct label. However, if any of the directories `generated`, `v2`, or `models` exist in the path, condition **c/d/e** would take precedence, mapping to `@example/core`. This establishes that **condition b** directly maps to `@example/sdk-tooling` when unobscured by other rules. 

**Skill:**  
When a path starts with `sdk/tests/` and does not contain `generated`, `v2`, or `models` directories, it is assigned to `@example/sdk-tooling`. Other conditions (e.g., `generated`, `v2`, or `models`) override this mapping. This is validated by the example, though alternative explanations (e.g., nested `payments` directories) remain untested.
