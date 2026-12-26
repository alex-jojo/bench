

# Unified Decision Procedure for File-to-Team Mapping

## **Priority Order of Conditions**
1. **Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign **`@example/payments`**.
2. **Condition b**: If the path starts with `sdk/tests/`:
   - If the path contains `generated`, `v2`, or `models` (conditions c, d, e), assign **`@example/payments`**.
   - Otherwise, assign **`@example/quality`**.
3. **Condition c/d/e + f**: If the path contains `generated`, `v2`, or `models` **and** ends with `.py`, assign **`@example/sdk-tooling`**.
4. **Default**: Assign **`@example/core`**.

---

## **Key Rules and Exceptions**
- **Condition a overrides all others** (e.g., `sdk/tests/payments/...` → `@example/payments` even if `v2`/`models` are present).
- **Paths in `sdk/tests/` with `generated`/`v2`/`models`** → `@example/payments` (H08).
- **Paths in `sdk/tests/` without `generated`/`v2`/`models`** → `@example/quality` (H02, H06).
- **`generated`/`v2`/`models` + `.py`** in `sdk/src/` → `@example/sdk-tooling` (H07, H13).
- **`generated` in `sdk/src/` without `.py`** → `@example/core` (H18).
- **`generated` + `v2` + `models`** → `@example/payments` (H13), **not** `@example/core` (H11).
- **`v2`/`models` in `sdk/src/`** → `@example/sdk-tooling` (H07, H12).

---

## **Unresolved Conflicts**
- **H20's Example**: `sdk/tests/payments/v2/custom/models/refund.test.ts` was labeled `@example/core`, contradicting the rule that `payments` in `sdk/tests/` → `@example/payments`. This may indicate a special case or error in the feedback.
- **Generated in `sdk/src/`**: Conflicting rules exist for `@example/core` vs. `@example/sdk-tooling` (H18 vs. H07). Use `@example/core` unless explicitly tied to tooling logic.

---

## **Instance-Specific Guidance**
- **Prioritize condition a** (payments directory) first.
- **In `sdk/tests/`**, check for `generated`/`v2`/`models` to determine between `@example/payments` and `@example/quality`.
- **For `sdk/src/`**, use `generated`/`v2`/`models` + `.py` to map to `@example/sdk-tooling`.
- **Default to `@example/core`** only when no conditions apply.