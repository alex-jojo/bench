---
name: CO-co10-h14
description: |
  The example indicates that the path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` is correctly labeled as `@example/sdk-tooling`. This suggests that none of the conditions a, b, c, d, or e are met, and the default is applied. However, this contradicts the path's structure, which satisfies condition a (directory after `sdk/tests/` is `payments`).
---

The example indicates that the path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` is correctly labeled as `@example/sdk-tooling`. This suggests that none of the conditions a, b, c, d, or e are met, and the default is applied. However, this contradicts the path's structure, which satisfies condition a (directory after `sdk/tests/` is `payments`). 

**Skill:**  
The correct team is determined by the first true condition in the order: a (directory after `sdk/src/` or `sdk/tests/` is `payments`), then b (path starts with `sdk/tests/`), then c/d/e (directories `generated`, `v2`, or `models`), with the default being `@example/sdk-tooling`. However, the example shows that even when a is true, the default is used, implying a possible error in the conditions' interpretation or the example. 

**Unresolved Alternative:**  
The example may have a special rule where `payments` in the directory after `sdk/tests/` does not trigger condition a, or the conditions are ordered differently. Further clarification is needed. 

**Instance-Specific Guidance:**  
Always verify that the path meets the conditions in order. If a is true, use `@example/payments`. If not, check b, then c/d/e, and finally use the default. The example's correctness may require re-evaluating the condition order or exceptions.
