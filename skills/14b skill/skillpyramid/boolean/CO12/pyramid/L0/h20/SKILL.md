---
name: CO-co12-h20
description: |
  **Skill:**
---

**Skill:**  
If a file path starts with `sdk/tests/` (condition **b**) and contains the `generated` directory (condition **c**), but does **not** include `v2` (condition **d**) or `models` (condition **e**), the default team `@example/quality` applies. This overrides the assumption that `generated` in tests maps to `@example/sdk-tooling`.  

**Evidence:**  
- Trajectory H20: Path `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` has **b** (true) and **c** (true), but **d** (false) and **e** (false). Feedback confirms `@example/sdk-tooling` is incorrect, implying the default `@example/quality` is correct here.  

**Unresolved Alternatives:**  
- Could **condition 3** involve `v2` or `models` to override the default? Not confirmed by this example.  
- Could **condition 2** prioritize `generated` in tests as `@example/quality`? Possible, but no evidence yet.  

**Instance-Specific Guidance:**  
Avoid mapping `generated` in tests to `@example/sdk-tooling` unless `v2` or `models` are explicitly present. Default to `@example/quality` otherwise.
