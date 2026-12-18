

**Skill**:  
When evaluating a file path, follow this priority order:  
1. **Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`.  
2. **Condition c/d/e/f**: If any directory component is `generated`, `v2`, `models`, or the filename ends with `.py`, assign to `@example/sdk-tooling`.  
3. **Condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.  
4. **Default**: If none of the above apply, use the default (untested, but likely `@example/core`).  

**Instance-Specific Guidance**:  
- **Condition a** takes precedence over `sdk/tests/` paths (condition b) and tooling directories (condition c/d/e/f).  
- **Condition c/d/e/f** overrides `sdk/tests/` paths if present, mapping to `@example/sdk-tooling`.  
- **Condition b** applies only if no higher-priority conditions are met.  
- **Unresolved Alternatives**:  
  - The default label (`@example/core`) remains untested and requires further validation.  
  - Overlapping conditions (e.g., `sdk/tests/payments/` with `generated/`) are resolved by prioritizing `a` first.  
  - Paths with `v2` or `models` in non-`sdk` contexts may map differently, but this is untested.  

**Example**:  
- `sdk/tests/payments/v1/generated/models/refund.test.ts` → `@example/payments` (condition a).  
- `sdk/src/orders/v1/generated/models/dispatch.ts` → `@example/sdk-tooling` (condition c).  
- `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` → `@example/quality` (condition b).  
- `sdk/tests/orders/v1/generated/models/test_dispatch.py` → `@example/sdk-tooling` (condition c).  

**Unresolved**:  
- The default label’s team assignment is unconfirmed.  
- Condition `f` (`.py` files) may overlap with `c` (generated), but no examples clarify this.