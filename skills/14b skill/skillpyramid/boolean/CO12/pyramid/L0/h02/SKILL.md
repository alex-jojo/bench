---
name: CO-co12-h02
description: |
  Skill for Path Labeling
---

### Skill for Path Labeling

**Observation:**  
When a file path ends with `.py` (condition **f**), and the path does **not** match conditions **a** (payments module) or **b** (tests directory), the team label is **@example/sdk-tooling**. This is supported by trajectory **H02**, where the path `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` (ending in `.py`) was correctly labeled as `@example/sdk-tooling`.

**Unresolved Alternatives:**  
- Other paths ending in `.py` might map to different teams (e.g., `@example/core` or `@example/quality`) if conditions **a** or **b** are true.  
- No evidence yet links **f** to `@example/core` or other labels, but this remains possible for untested paths.  

**Instance-Specific Guidance:**  
Prioritize **f** (`.py` files) for `@example/sdk-tooling` unless **a** or **b** are true. Default to `@example/core` if none apply.
