---
name: CO-co03-h03
description: |
  The correct team for the path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` is determined by the first applicable condition. The path starts with `sdk/tests/` (condition **b**), which maps to the team `@example/quality`. This is confirmed by the feedback, indicating the submission was correct.
---

The correct team for the path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` is determined by the first applicable condition. The path starts with `sdk/tests/` (condition **b**), which maps to the team `@example/quality`. This is confirmed by the feedback, indicating the submission was correct. 

**Skill:**  
If the file path starts with `sdk/tests/`, the team is `@example/quality`. If the directory after `sdk/src/` or `sdk/tests/` is `payments`, the team is `@example/payments`. If any directory in the path is `generated`, `v2`, or `models`, the team is `@example/sdk-tooling`. Otherwise, the default is `@example/core`.  

**Unresolved Alternative:**  
The conditions could be interpreted differently if the path includes `generated`, `v2`, or `models` in deeper directories, but the example path does not trigger these. The feedback confirms `@example/quality` is correct for paths starting with `sdk/tests/`.
