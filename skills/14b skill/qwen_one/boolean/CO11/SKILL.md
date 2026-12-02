

```markdown
### Skill: File Ownership Determination Based on Path Structure

**Guidance for Labeling Files:**

1. **Orders Module in Tests:**  
   - If the path starts with `sdk/tests/orders/`, label as `@example/quality`.  
   *(Trajectory IDs: H05, H10, H13, H16)*

2. **Payments Module in Tests with Codecs:**  
   - If the path starts with `sdk/tests/payments/`, contains `codecs` in the directory structure, and ends with `.test.ts`, label as `@example/payments`.  
   *(Trajectory IDs: H03, H08, H18)*

3. **Payments Module in Tests with Models:**  
   - If the path starts with `sdk/tests/payments/`, contains `models` in the directory structure:  
     - Label as `@example/core` if the path includes `v2` or `generated`.  
     - Label as `@example/payments` otherwise.  
   *(Trajectory IDs: H07, H08, H12)*

4. **Generated or Python Files in Src:**  
   - If the path starts with `sdk/src/` and contains `generated` or ends with `.py`, label as `@example/core`.  
   *(Trajectory IDs: H06, H14, H15, H17)*

5. **Python Files in Tests:**  
   - If the path starts with `sdk/tests/` and ends with `.py`, label as `@example/sdk-tooling`.  
   *(Trajectory IDs: H02, H09, H18)*

**Unresolved Alternatives:**  
- Files in `sdk/tests/payments/` with `models` but no `v2` or `generated` (e.g., `H08`) may have ambiguous labeling if the version (`v1`) is not explicitly considered.  
- Files in `sdk/src/` without `generated` or `.py` extensions (e.g., `H17`) may require additional rules if they fall outside the default `@example/core` label.  

**Default:**  
If none of the above conditions apply, label as `@example/core`.  
```