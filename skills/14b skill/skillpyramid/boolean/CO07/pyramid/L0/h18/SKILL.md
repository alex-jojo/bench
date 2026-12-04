---
name: CO-co07-h18
description: |
  Provisional Skill for Path-Based Team Assignment
---

### Provisional Skill for Path-Based Team Assignment

**Observation:**  
In trajectory **H18**, the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` includes the directory component `generated` and ends with `.py`. The submitted label `@example/sdk-tooling` was marked **incorrect**, implying the correct team is **not** `@example/sdk-tooling`.

**Inference:**  
- **Condition 3** (presence of `generated`, `v2`, or `models` **and** `.py` file) likely maps to **`@example/core`**, not `@example/sdk-tooling`.  
- The presence of `generated` (a synthetic code generation directory) and `.py` (a Python file) suggests the file is auto-generated tooling, which aligns with **core infrastructure** rather than SDK-specific tooling.

**Guidance for Future Cases:**  
If a file path contains **`generated`** (at any depth) **and** ends with **`.py`**, assign it to **`@example/core`**. This overrides other conditions (e.g., `sdk/src/` or `sdk/tests/` prefixes) in this instance.

**Unresolved Alternatives:**  
- No evidence rules out that `generated` files in `sdk/tests/` might map to `@example/quality` (e.g., test scaffolding).  
- Further feedback is needed to confirm whether `v2` or `models` directories with `.py` files also map to `@example/core`.  

**Example:**  
- `sdk/src/payments/models/user.py` → `@example/payments` (condition a).  
- `sdk/tests/generated/api.py` → `@example/core` (condition c + f).  
- `sdk/src/v2/utils.py` → `@example/core` (condition d + f, if applicable).
