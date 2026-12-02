

```markdown
### Unified Decision Procedure for File Ownership Assignment

#### **Order of Conditions and Team Mapping**

1. **Condition a**: Path starts with `sdk/src/payments/` or `sdk/tests/payments/`  
   - **Team**: `@example/payments`  
   - **Precedence**: Highest priority. Overrides other conditions (including `generated`, `v2`, or `models`) if true.  
   - **Example**: `sdk/src/payments/v1/generated/models/refund.ts` → `@example/payments` (H14, H20).  
   - **Conflict Note**: Some sources (H09, H10) suggest `generated` may override `payments`, but most sources (H14, H20) prioritize `payments`. This remains unresolved.

2. **Condition b**: Path starts with `sdk/tests/`  
   - **Team**: Default to `@example/sdk-tooling` unless overridden.  
   - **Sub-checks**:  
     - **Conditions c/d/e**: If `generated`, `v2`, or `models` present in path at any depth → `@example/sdk-tooling` (H05, H17).  
     - **Condition f**: If file ends with `.py` **and** no `generated`/`v2`/`models` → `@example/quality` (H03, H15).  
     - **Else**: Default to `@example/core` (H19).  
   - **Example**: `sdk/tests/payments/v1/custom/models/test_refund.py` → `@example/payments` (H13), but `sdk/tests/orders/v2/models/test_refund.py` → `@example/sdk-tooling` (H17).

3. **Conditions c/d/e**: Path contains `generated`, `v2`, or `models` at any depth  
   - **Team**: `@example/sdk-tooling` (H05, H17).  
   - **Exception**: If `payments` is the immediate subdirectory under `sdk/src/` or `sdk/tests/` (condition a), this is overridden (H14, H20).  

4. **Condition f**: File ends with `.py`  
   - **Team**: `@example/quality` **only if** not under `sdk/src/payments/` or `sdk/tests/payments/` (H03, H15).  
   - **Exception**: If under `sdk/tests/` and no `generated`/`v2`/`models`, assign to `@example/quality` (H03).  

5. **Default**:  
   - If none of the above apply, assign to `@example/core` (H19).  

---

#### **Unresolved Conflicts and Alternatives**

- **Condition a vs. c/d/e**:  
  - Some sources (H09, H10) suggest `generated`/`v2`/`models` can override `payments` (e.g., `sdk/src/payments/v2/generated/...` → `@example/sdk-tooling`).  
  - Most sources (H14, H20) prioritize `payments` regardless of deeper directories.  
  - **Recommendation**: Prioritize `a` unless explicitly stated otherwise. Further data is needed to resolve this conflict.

- **Condition b and f**:  
  - `sdk/tests/` paths with `.py` may map to `@example/quality` (H03) or `@example/sdk-tooling` (H11, H19), depending on presence of `generated`/`v2`/`models`.  
  - **Recommendation**: Check for `generated`/`v2`/`models` first in `sdk/tests/` paths. If none, use `.py` to assign to `@example/quality`.

- **Condition e (models)**:  
  - In H12, `models` + non-`.py` → `@example/quality`.  
  - In H17, `models` → `@example/sdk-tooling`.  
  - **Recommendation**: `models` likely maps to `@example/sdk-tooling` (H17), but this conflicts with H12. Further examples are required.

---

#### **Instance-Specific Guidance**

- **Always prioritize condition a** (payments under `sdk/src`/`tests`) first.  
- **In `sdk/tests/` paths**, check for `generated`/`v2`/`models` before evaluating `.py` files.  
- **For non-test paths** without `payments`, check for `generated`/`v2`/`models` → `@example/sdk-tooling`.  
- **Default to `@example/core`** only if no other conditions apply.  
- **Document conflicts**:  
  - `a` vs. `c/d/e`  
  - `b` and `f` in `sdk/tests/`  
  - `models` mapping to `@example/quality` vs. `@example/sdk-tooling`  
```