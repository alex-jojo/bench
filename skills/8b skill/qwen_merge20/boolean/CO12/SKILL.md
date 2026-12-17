

**Skill:**  
When evaluating a file path, follow these priority rules to determine the team ownership:  

1. **Check for `generated` (c), `v2` (d), or `models` (e) directories **and** a `.py` filename (f):**  
   - If true, assign to `@example/core`.  
   - *Note:* This rule overrides other conditions if the filename ends with `.py`.  

2. **Check if the path starts with `sdk/tests/payments/` (a):**  
   - If true, assign to `@example/payments`.  

3. **Check if the path starts with `sdk/tests/` (b):**  
   - If true, assign to `@example/quality`.  

4. **Default:** If none of the above apply, assign to `@example/sdk-tooling`.  

**Guidance:**  
- **Priority Order:** Conditions are evaluated in the order listed above.  
- **Edge Cases:**  
  - `generated` directories (c) map to `@example/quality`, not `@example/core`.  
  - `v2` directories (d) map to `@example/sdk-tooling` unless overridden by `generated` (c) or `models` (e) with `.py` filenames.  
  - Paths under `sdk/src/payments/` (a) may map to `@example/quality` if `v2` or `models` are present, overriding `@example/payments`.  
- **Unresolved Alternatives:**  
  - The interaction between `v2` (d) and `models` (e) with other conditions (e.g., `a`, `b`) requires further testing.  
  - The role of `.ts` filenames in overriding `.py`-based rules remains untested.  

**Example:**  
For `sdk/tests/payments/v2/generated/models/refund.test.ts`:  
- `generated` (c) and `v2` (d) are present, but the filename ends with `.ts` (f is false).  
- Condition 1 fails, so check condition 2 (a): path starts with `sdk/tests/payments/` → `@example/payments`.  
- However, if `generated` (c) is present and `v2` (d) is also present, `@example/quality` might override, but this requires explicit validation.