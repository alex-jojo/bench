

**Skill:**  
Evaluate the file path using the following priority order:  
1. **Condition b** (path starts with `sdk/tests/`) → assign to `@example/quality`.  
2. **Condition a** (path starts with `sdk/src/payments/` or `sdk/tests/payments/`) → assign to `@example/payments`.  
3. **Condition c/d/e** (any directory component is `generated`, `v2`, or `models`) → assign to `@example/sdk-tooling` (if `generated` is present) or `@example/core` (if `v2`/`models` are present).  
4. **Default** → assign to `@example/core`.  

**Instance-specific Guidance:**  
- **Condition b** takes precedence over all other conditions, including `a` and `c/d/e`.  
- **Condition a** overrides `c/d/e` unless the path contains `generated` (which maps to `@example/sdk-tooling`).  
- **Condition c/d/e** may override `a` in specific cases (e.g., `v2`/`models` in `sdk/src/payments/` paths, as in H01), but this is unresolved and should be validated.  
- **Generated** directories in `sdk/tests/` paths (e.g., `sdk/tests/orders/v2/generated/`) map to `@example/payments`, overriding `b` in such cases.  

**Unresolved Alternatives:**  
- **Condition c/d/e** may map to `@example/core` or `@example/sdk-tooling` depending on context, requiring further validation.  
- **Condition a** may map to `@example/core` (as in H017) or `@example/payments` (as in H07), creating ambiguity.  
- **Overlap between conditions** (e.g., `sdk/tests/payments/v2/`) requires explicit priority rules, which are not fully defined in the sources.  

**Example Application:**  
- `sdk/src/payments/v2/models/refund.ts` → **@example/core** (due to `v2`/`models` overriding `a`).  
- `sdk/tests/payments/v1/generated/codecs/test_refund.py` → **@example/payments** (due to `generated` overriding `b`).  
- `sdk/tests/orders/v2/custom/models/test_dispatch.py` → **@example/quality** (condition `b` takes precedence).  
- `sdk/src/payments/v2/custom/models/refund.py` → **@example/core** (if `v2`/`models` override `a`).  

This skill balances the conflicting rules while prioritizing the most consistent patterns from the sources.