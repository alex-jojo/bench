---
name: CO-co04-h15
description: |
  The observation establishes that paths matching **condition a** (directories immediately after `sdk/src/` or `sdk/tests/` being `payments`) are consistently mapped to `@example/payments`. This aligns with the example path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py`, which satisfies **a** and defaults to `@example/payments` despite also satisfying **b** (starting with `sdk/tests/`).
---

The observation establishes that paths matching **condition a** (directories immediately after `sdk/src/` or `sdk/tests/` being `payments`) are consistently mapped to `@example/payments`. This aligns with the example path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py`, which satisfies **a** and defaults to `@example/payments` despite also satisfying **b** (starting with `sdk/tests/`). 

**Skill**:  
When a path’s directory structure includes `sdk/tests/payments/` (or `sdk/src/payments/`), the team is `@example/payments` (condition **a**). This overrides other conditions like **b** due to evaluation order. However, paths meeting **b** (starting with `sdk/tests/`) without **a** may map to different teams (e.g., `@example/quality`), but this remains untested. The example confirms **a** → `@example/payments`, but other condition mappings (e.g., **b** → `@example/quality`, **c/d/e** → `@example/sdk-tooling`, or **f** → `@example/core`) require further validation. 

**Guidance**:  
Prioritize **a** for `payments`-related paths. For `sdk/tests/` paths not under `payments`, evaluate **b** next. Unresolved: Whether **b** maps to `@example/quality` or another team.
