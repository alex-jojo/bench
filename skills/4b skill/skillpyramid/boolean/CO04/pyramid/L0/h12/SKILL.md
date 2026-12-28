---
name: CO-co04-h12
description: |
  The file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` satisfies **condition c** (a directory component is exactly `generated`). This takes precedence over other conditions. The team associated with `generated` directories is **@example/sdk-tooling**.
---

The file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` satisfies **condition c** (a directory component is exactly `generated`). This takes precedence over other conditions. The team associated with `generated` directories is **@example/sdk-tooling**. 

**Skill:**  
If a file path contains a `generated` directory component, the team is **@example/sdk-tooling**. This is confirmed by the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` satisfying condition c. The submitted label `@example/quality` was incorrect.  

**Unresolved Alternative:**  
If the path had satisfied condition a (e.g., `sdk/src/payments/...`), the team would be `@example/payments`. However, this is not the case here. The filename ending in `.py` (condition f) does not override condition c.  

**Instance-Specific Guidance:**  
Check for `generated` directories in the path first. If present, assign `@example/sdk-tooling`.
