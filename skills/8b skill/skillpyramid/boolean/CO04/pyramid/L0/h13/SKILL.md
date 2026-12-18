---
name: CO-co04-h13
description: |
  The observations establish that paths matching condition **a** (directories immediately following `sdk/tests/` or `sdk/src/` being exactly `payments`) are assigned to `@example/payments`. This is confirmed by the correct submission for the path `sdk/tests/payments/v1/generated/codecs/test_refund_codec.py`, which satisfies **a**.
---

The observations establish that paths matching condition **a** (directories immediately following `sdk/tests/` or `sdk/src/` being exactly `payments`) are assigned to `@example/payments`. This is confirmed by the correct submission for the path `sdk/tests/payments/v1/generated/codecs/test_refund_codec.py`, which satisfies **a**. 

**Instance-specific guidance**:  
- **Condition a** takes precedence over other conditions (e.g., `generated`, `v1`, or `models` directories) when evaluating ownership.  
- **Unresolved alternative**: If a path satisfies both **a** and **b** (e.g., `sdk/tests/payments/...`), **a** still overrides **b**. However, no example exists to confirm this edge case.  

**Skill for future cases**:  
When a path starts with `sdk/tests/payments/` (i.e., the directory immediately after `sdk/tests/` is `payments`), assign it to `@example/payments`. Other conditions (e.g., `generated`, `v2`, or `models`) are irrelevant unless **a** is not satisfied.
