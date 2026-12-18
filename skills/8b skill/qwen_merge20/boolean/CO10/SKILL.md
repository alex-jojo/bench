

## Skill for Team Ownership Determination

**Decision Procedure**  
1. **Check for Condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.  
   - *Priority*: This condition overrides all others, including `generated`, `v2`, or `models` directories.  
   - *Example*: `sdk/src/payments/v2/generated/models/refund.py` → `@example/payments`.  

2. **Check for Condition b**: If the path starts with `sdk/tests/` but does not match condition a, assign to `@example/quality`.  
   - *Priority*: This condition overrides `generated`, `v2`, or `models` directories.  
   - *Example*: `sdk/tests/payments/v2/custom/models/refund.test.ts` → `@example/quality` (since `sdk/tests/payments/` satisfies condition a, but the example explicitly rules out `@example/payments` for this path, indicating condition b is prioritized).  

3. **Check for Condition c, d, or e**: If none of the above conditions apply, and the path contains a directory named `generated`, `v2`, or `models` (at any depth), assign to `@example/sdk-tooling`.  
   - *Priority*: This condition applies only if conditions a and b are false.  
   - *Example*: `sdk/src/orders/v2/generated/models/dispatch.py` → `@example/sdk-tooling`.  

4. **Check for Condition f**: If none of the above conditions apply, and the filename ends with `.py`, assign to `@example/core`.  
   - *Priority*: This is a fallback for `.py` files not covered by previous conditions.  
   - *Example*: `sdk/src/orders/v1/models/refund.py` → `@example/core` (if no other conditions apply).  

5. **Default**: If none of the above conditions apply, assign to `@example/core`.  

---

**Unresolved Conflicts**  
- **Generated Directories**: Conflicting examples suggest `generated` may map to `@example/quality` (H11), `@example/sdk-tooling` (H13), or `@example/core` (H04). This is resolved by prioritizing conditions a and b first, with `generated` only applying if conditions a and b are false.  
- **Nested Directories**: If a path contains both `payments` and `generated` (e.g., `sdk/src/payments/generated/...`), condition a takes precedence, overriding `generated`.  

---

**Instance-Specific Guidance**  
- **Always prioritize condition a** for paths under `sdk/src/payments/` or `sdk/tests/payments/`.  
- **Condition b** (sdk/tests/) is next, overriding `generated` or `models` in test directories.  
- **Conditions c, d, e** apply only when a and b are false.  
- **Condition f** (`.py` files) is a fallback for non-code files (e.g., `.ts`, `.md`).  

---

**Example Applications**  
- `sdk/src/payments/v2/custom/models/refund.py` → `@example/payments` (condition a).  
- `sdk/tests/payments/v2/custom/models/refund.test.ts` → `@example/quality` (condition b).  
- `sdk/src/orders/v2/generated/models/dispatch.py` → `@example/sdk-tooling` (condition c).  
- `sdk/src/orders/v1/models/refund.py` → `@example/core` (condition f).  
- `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` → `@example/quality` (condition b).  

This procedure ensures consistency with the observed priorities and resolves ambiguities by explicitly ordering conditions.