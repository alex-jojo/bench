

### Skill: Determine Team Ownership Based on File Path Components

**Guidance for Future Cases:**
1. **Check for `generated` in the path**:
   - If the path starts with `sdk/tests/`:
     - **`generated` present** → label `@example/core` if the directory after `sdk/tests/` is `payments`, or `@example/payments` if the directory is `orders`.
     - **No `generated`** → label `@example/payments` if the directory after `sdk/tests/` is `payments`.
   - If the path starts with `sdk/src/`:
     - **`generated` present** → label `@example/quality` if the directory after `sdk/src/` is `payments`, or `@example/sdk-tooling` if the directory is `orders`.

2. **Check for `custom` and `models` in `sdk/src/`**:
   - If the directory after `sdk/src/` is `orders` and the path contains `custom/models`, label `@example/payments`.
   - If the directory after `sdk/src/` is `payments` and the path contains `custom/models`, label `@example/quality`.

**Unresolved Alternatives:**
- The rule for `sdk/tests/` with `generated` and `payments` (label `@example/core`) conflicts with `sdk/tests/payments/` without `generated` (label `@example/payments`). This may require additional context or exceptions.
- Cases with `v2` or `v1` in the path do not consistently affect the label, so they are not explicitly addressed in the rule. 

**Supporting Trajectory IDs:**
- **H04, H17**: `sdk/tests/payments/` without `generated` → `@example/payments`.
- **H07, H11**: `generated` in `sdk/tests/` → `@example/core` (if `payments`) or `@example/payments` (if `orders`).
- **H05, H20**: `generated` in `sdk/src/` → `@example/sdk-tooling` (orders) or `@example/quality` (payments).
- **H14, H06**: `custom/models` in `sdk/src/` → `@example/payments` (orders) or `@example/quality` (payments).