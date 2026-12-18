

**Skill**:  
Evaluate the file path against the following conditions in order:  

1. **Condition a**: If the path starts with `sdk/tests/payments/` (i.e., the directory immediately after `sdk/tests/` is `payments`), assign to `@example/payments`.  
2. **Condition b**: If the path starts with `sdk/tests/` (but not `sdk/tests/payments/`), assign to `@example/quality`.  
3. **Condition c/d/e**: If any directory component is `generated`, `v2`, or `models`, assign to `@example/sdk-tooling`.  
4. **Condition f**: If the filename ends with `.py` and none of the above conditions are met, assign to `@example/core`.  
5. **Default**: If none of the above conditions are met, default to `@example/quality`.  

**Guidance**:  
- **Condition a** takes precedence over **condition b**, ensuring paths like `sdk/tests/payments/...` map to `@example/payments` even if they start with `sdk/tests/`.  
- **Condition b** overrides **c/d/e** for paths under `sdk/tests/`, ensuring `@example/quality` is prioritized.  
- **Condition c/d/e** overrides **f** for paths with `generated`, `v2`, or `models` directories.  
- **Condition f** is only used when no other conditions apply.  
- **Unresolved**: Paths with nested directories (e.g., `sdk/tests/payments/v2/generated/...`) are assumed to follow **condition a** unless explicitly tested.  

**Example**:  
- `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` → `@example/payments` (condition a).  
- `sdk/tests/orders/v1/custom/models/dispatch.test.ts` → `@example/quality` (condition b).  
- `sdk/src/orders/v1/generated/...` → `@example/sdk-tooling` (condition c).  
- `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` → `@example/core` (condition f).  
- `sdk/tests/orders/v2/generated/models/dispatch.test.ts` → `@example/quality` (condition b).  

**Unresolved Alternatives**:  
- Could `v2`-labeled tests under `sdk/tests/` map to `@example/sdk-tooling`?  
- Could `.py` files under `sdk/tests/` map to `@example/core` despite condition b?  
- Are there edge cases where `generated`, `v2`, or `models` override condition b?  

**Instance-Specific Notes**:  
- Prioritize **condition a** for `sdk/tests/payments/` paths.  
- **Condition b** is the default for `sdk/tests/` paths unless overridden by **a**.  
- **Condition c/d/e** is evaluated only if **a** and **b** are false.  
- **Condition f** is a fallback for `.py` files not matching other criteria.