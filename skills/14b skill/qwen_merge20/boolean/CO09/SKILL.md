

```markdown
# Combined Decision Procedure for Team Assignment

## Ordered Conditions and Labels

1. **Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`.  
   - *Example*: `sdk/tests/payments/v2/models/file.py` → `@example/payments`  
   - *Overrides all other conditions* (H01, H08, H13, H16, H18, H20).

2. **Condition b**: If the path starts with `sdk/tests/` (but **not** `payments` due to condition a):  
   - **Sub-condition c/d/e**: If the path contains `generated`, `v2`, or `models` (at any depth), assign to `@example/sdk-tooling`.  
     - *Example*: `sdk/tests/orders/v2/generated/models/file.test.ts` → `@example/sdk-tooling`  
   - **Default**: If none of c/d/e apply, assign to `@example/quality`.  
     - *Example*: `sdk/tests/utils/file.test.ts` → `@example/quality`  
   - *Resolves conflict in H14 (assign to quality) and H17 (assign to sdk-tooling if c/d/e are present)*.

3. **Condition c/d/e**: If the path contains `generated`, `v2`, or `models` (at any depth), assign to `@example/sdk-tooling`.  
   - *Example*: `sdk/src/orders/v1/models/file.py` → `@example/sdk-tooling`  
   - *Overrides condition b (if not in `sdk/tests/`)* (H05, H06, H10, H15).

4. **Default**: If none of the above conditions apply, assign to `@example/core`.  
   - *Example*: `sdk/src/core/file.js` → `@example/core`  
   - *Resolves H09 (default to core if no conditions apply)*.

---

## Instance-Specific Guidance

- **Prioritize condition a** (immediate `payments` directory) first.  
- **Within `sdk/tests/`**, use `generated`, `v2`, or `models` to override to `@example/sdk-tooling`; otherwise, use `@example/quality`.  
- **Outside `sdk/tests/`**, use `generated`, `v2`, or `models` to map to `@example/sdk-tooling`; otherwise, use `@example/core`.  
- **Filename extensions** (e.g., `.py`) are **not** decision conditions unless explicitly tied to `generated`, `v2`, or `models` (H15).  

---

## Unresolved Alternatives

- **`@example/quality` vs. `@example/sdk-tooling` in `sdk/tests/`**:  
  - If a test file in `sdk/tests/` has no `generated`, `v2`, or `models`, assign to `@example/quality` (H14).  
  - If such a file has `generated`/`v2`/`models`, assign to `@example/sdk-tooling` (H17).  

- **`.py` files without `generated`/`v2`/`models`**:  
  - Default to `@example/core` (H09), even if the file is in `sdk/src/` (H19).  

- **Ambiguity in `@example/core`**:  
  - No explicit rules for files in `sdk/src/` with no `payments`, `generated`, `v2`, or `models` (H09).  
  - Files in `sdk/tests/` without `generated`/`v2`/`models` map to `@example/quality` (H14), not `@example/core`.  

```