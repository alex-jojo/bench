---
name: CO-co02-h14
description: |
  The correct team for the file path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` is determined by the conditions outlined in the task. The path starts with `sdk/tests/`, which satisfies **condition b** (the path starts with `sdk/tests/`). This directly maps to the label `@example/quality`.
---

The correct team for the file path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` is determined by the conditions outlined in the task. The path starts with `sdk/tests/`, which satisfies **condition b** (the path starts with `sdk/tests/`). This directly maps to the label `@example/quality`. 

**Key Insight**:  
The submission was correct because the path begins with `sdk/tests/`, triggering **condition b**. This overrides other potential conditions (like `a` or `c`) due to the evaluation order. The example confirms that `@example/quality` is the correct label for paths in the `sdk/tests/` directory.

**Skill**:  
The team is determined by the first true condition in the order:  
1. If the path starts with `sdk/tests/`, label is `@example/quality`.  
2. If the directory after `sdk/src/` or `sdk/tests/` is `payments`, label is `@example/payments`.  
3. If any directory is `generated`, `v2`, or `models`, label is `@example/sdk-tooling`.  
4. Default: `@example/core`.  

**Unresolved Alternative**:  
The order of conditions (e.g., `b` before `a`) is critical. While the problem states the conditions are evaluated in order `a → b → c`, the example implies `b` takes precedence. This ambiguity requires further clarification.  

**Instance-Specific Guidance**:  
Always check `b` (path starts with `sdk/tests/`) first. If true, use `@example/quality`. Otherwise, proceed to other conditions.
