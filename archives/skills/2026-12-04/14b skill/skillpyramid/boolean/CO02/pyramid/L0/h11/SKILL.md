---
name: CO-co02-h11
description: |
  **Provisional Skill for File Ownership Assignment**
---

**Provisional Skill for File Ownership Assignment**

- **If** the path starts with `sdk/tests/`, assign `@example/quality`.  
  *(Supported by trajectory H11: "sdk/tests/payments/v1/generated/codecs/test_refund_codec.py" → @example/quality.)*  

- **Else if** the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`.  

- **Else if** any directory component is `generated`, `v2`, or `models` **and** the filename ends with `.py`, assign `@example/sdk-tooling`.  

- **Default** to `@example/core` otherwise.  

**Unresolved Alternatives**:  
- No evidence yet confirms whether `@example/core` applies to non-test files outside `payments` or generated code.  
- No examples yet distinguish between `@example/payments` and `@example/sdk-tooling` for files in `sdk/src/payments/` vs. `sdk/src/models/`.
