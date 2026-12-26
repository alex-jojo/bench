

### Skill for File Ownership Labeling

**Rule:**  
If the path starts with `sdk/tests/` and contains `generated` or `models` at any depth, label `@example/core`.  
If the path starts with `sdk/src/payments` or `sdk/tests/payments` (i.e., `a` is true), and contains `custom` in the directory structure:  
- Label `@example/payments` if the file is in `codecs` **and** the path is in `sdk/tests/`.  
- Label `@example/quality` if the file is in `codecs` or `models` **and** the path is in `sdk/src/`.  
If the path contains `custom` **and** the directory immediately after `sdk/src/` or `sdk/tests/` is `orders`, label `@example/sdk-tooling`.  
Default to `@example/core` if none of the above apply.

---

**Supporting Trajectories:**  
- **H01, H05, H08, H19, H20:** Paths with `generated` or `models` under `sdk/tests/` or `sdk/src/` → `@example/core`.  
- **H06, H15:** `sdk/src/payments/custom/` with `codecs` or `models` → `@example/quality`.  
- **H18:** `sdk/tests/payments/custom/codecs/` → `@example/payments`.  
- **H02, H04, H10, H12, H13:** `custom` under `orders` in `src` or `tests` → `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- **H07:** Path `sdk/tests/payments/v2/generated/codecs/...` was labeled `@example/payments` (correct), but the rule would suggest `@example/core` due to `generated`. This may indicate an exception for `payments` in `tests` with `generated`, or a misalignment in the rule.  
- **H17:** `sdk/tests/payments/custom/models/...` was submitted as `@example/payments` (incorrect), but the rule would label it `@example/core` or `@example/quality` depending on context.  

**Instance-Specific Guidance:**  
- Prioritize `a` (payments in the path) over `b` (tests) when `custom` or `generated` is present.  
- Treat `generated` in `tests` under `payments` as a special case (possibly `@example/payments`).  
- Confirm if `@example/core` applies to all `generated`/`models` in `tests` unless explicitly overridden by `a`.