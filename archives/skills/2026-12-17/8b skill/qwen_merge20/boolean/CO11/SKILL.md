

### Skill:  
**If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)**, the team is `@example/payments`.  
**Else if the path starts with `sdk/tests/` (condition b)**, the team is `@example/quality`.  
**Else if the path contains a directory named `generated`, `v2`, or `models` (conditions c/d/e)**, the team is `@example/sdk-tooling`.  
**Otherwise, the default team is `@example/core`**.  

---

### Instance-Specific Guidance:  
1. **Condition a** (payments directory) takes precedence over other conditions. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, it is **always** mapped to `@example/payments`, even if other conditions (e.g., `generated`, `v2`, or `models`) are also present.  
2. **Condition b** (starting with `sdk/tests/`) maps to `@example/quality`, but this is **overridden** by condition a if both are true.  
3. **Conditions c/d/e** (directories `generated`, `v2`, or `models`) map to `@example/sdk-tooling`, but only if **none of the higher-priority conditions (a or b)** apply.  
4. **Default** (`@example/core`) is used when none of the conditions are met.  

---

### Unresolved Alternatives:  
- **Conflict in condition a mapping**: Some sources (e.g., H06) suggest that paths under `sdk/src/payments/` map to `@example/core`, while others (e.g., H01, H03) indicate `@example/payments`. This ambiguity remains unresolved.  
- **Priority of nested directories**: It is unclear whether deeper directories (e.g., `sdk/tests/payments/v2/`) override condition a or are considered part of the same rule.  
- **Interaction between conditions**: While condition a is prioritized, the evaluation order for `generated`, `v2`, or `models` (c/d/e) is not explicitly defined in all cases.  

---

### Example Application:  
- **Path**: `sdk/src/payments/v1/generated/refund_codec.ts`  
  - **Condition a** is true → **Team**: `@example/payments`  
- **Path**: `sdk/tests/payments/v2/models/test_refund.py`  
  - **Condition a** is true → **Team**: `@example/payments`  
- **Path**: `sdk/tests/orders/v2/generated/test_dispatch.py`  
  - **Condition b** is true (starts with `sdk/tests/`) but **condition a** is false → **Team**: `@example/quality`  
- **Path**: `sdk/src/orders/v1/custom/models/dispatch.py`  
  - **None of the conditions apply** → **Team**: `@example/core`