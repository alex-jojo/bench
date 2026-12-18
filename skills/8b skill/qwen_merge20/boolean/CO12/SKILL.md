

**Skill:**  
When evaluating a file path, prioritize the following conditions in order:  
1. **(c OR d OR e) AND f**: If the path contains `generated`, `v2`, or `models` **and** the filename ends with `.py`, assign to `@example/core`.  
2. **a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.  
3. **b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.  
4. **Default**: If none of the above apply, assign to `@example/sdk-tooling`.  

**Guidance:**  
- **Condition 1** (generated/v2/models + .py) overrides other conditions, including **a** and **b**.  
- **Condition a** (payments directory) takes precedence over **b** (tests path) but is overridden by **condition 1**.  
- **Condition b** (tests path) takes precedence over the default but is overridden by **condition 1**.  
- **Unresolved Conflicts:**  
  - Paths with `generated` (c) without `.py` (f) may map to `@example/quality` (e.g., H03), but this requires further validation.  
  - `v2`/`models` without `.py` (e.g., H15) may map to `@example/quality`, but this is untested.  
  - Paths in `sdk/tests/payments/` (a) are explicitly mapped to `@example/payments`, overriding **condition b**.  

**Example:**  
- `sdk/src/payments/v2/generated/models/refund.py` → **@example/core** (condition 1).  
- `sdk/tests/payments/v1/custom/models/refund.test.ts` → **@example/payments** (condition a).  
- `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` → **@example/core** (condition 1).  
- `sdk/tests/orders/v1/custom/models/test_dispatch.py` → **@example/quality** (condition b).  
- `sdk/src/payments/v1/custom/codecs/refund_codec.py` → **@example/payments** (condition a).  

**Unresolved Alternatives:**  
- Could `generated` directories without `.py` map to `@example/quality` (e.g., H03)?  
- Does `v2`/`models` without `.py` map to `@example/sdk-tooling` or `@example/quality`?  
- Are there exceptions where `sdk/tests/payments/` maps to `@example/sdk-tooling`?  

This skill balances observed patterns while acknowledging unresolved edge cases. Prioritize condition 1 first, then a, then b, and default to `@example/sdk-tooling` otherwise.