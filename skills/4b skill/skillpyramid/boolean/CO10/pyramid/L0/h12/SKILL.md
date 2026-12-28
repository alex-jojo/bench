---
name: CO-co10-h12
description: |
  The file path `sdk/src/payments/v2/generated/models/refund.ts` satisfies **condition a** (the directory immediately after `sdk/src/` is `payments`), which directly maps to the `@example/payments` team. While the path includes `v2`, `generated`, and `models` directories (which could trigger conditions c, d, or e), **condition a takes precedence** as the first valid rule. The filename ending in `.ts` (not `.py`) disqualifies condition f, but this does not override the directory structure.
---

The file path `sdk/src/payments/v2/generated/models/refund.ts` satisfies **condition a** (the directory immediately after `sdk/src/` is `payments`), which directly maps to the `@example/payments` team. While the path includes `v2`, `generated`, and `models` directories (which could trigger conditions c, d, or e), **condition a takes precedence** as the first valid rule. The filename ending in `.ts` (not `.py`) disqualifies condition f, but this does not override the directory structure. 

**Skill:**  
The team is determined by the first valid condition in the hierarchy. If the path starts with `sdk/src/payments/`, the team is `@example/payments`. Other directories like `v2`, `generated`, or `models` only matter if higher-priority conditions (like `sdk/src/payments/`) are not met.  

**Unresolved Alternative:**  
If the path were `sdk/src/payments/models/v2/generated/file.py`, condition a still applies, but `v2` and `generated` might conflict. However, the hierarchy ensures `@example/payments` is chosen first.  

**Instance Guidance:**  
Always prioritize `sdk/src/payments/` over other directories. `.py` files are irrelevant for team assignment unless `sdk/tests/` is involved.
