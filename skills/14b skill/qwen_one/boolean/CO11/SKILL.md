

### Skill: File Ownership Determination Based on Path Components

**Guidance for Future Cases:**

1. **Check for `generated` and `models` in any directory depth**:
   - If both `generated` and `models` are present in the path, assign `@example/core`.

2. **Check for `tests/` prefix and `v2` or `models` with `.py` extension**:
   - If the path starts with `sdk/tests/` and contains `v2` or `models`, and the filename ends with `.py`, assign `@example/sdk-tooling`.

3. **Check for `payments` in the immediate directory after `sdk/src/` or `sdk/tests/`**:
   - If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`.

4. **Default to `@example/quality`** if none of the above conditions are met.

---

### Resolved Alternatives:
- **`@example/core`** is triggered by the presence of both `generated` and `models` in the path (e.g., H12, H07, H15).
- **`@example/sdk-tooling`** is triggered by test files in `sdk/tests/` with `v2` or `models` and `.py` extensions (e.g., H02, H09).
- **`@example/payments`** is triggered by paths starting with `sdk/src/payments/` or `sdk/tests/payments/` (e.g., H03, H08).
- **`@example/quality`** is the default for paths not matching any of the above rules (e.g., H11, H13).

---

### Unresolved Alternatives:
- **Ambiguity in `v1` vs. `v2`**: Some cases (e.g., H06: `sdk/src/payments/v1/generated/...`) are labeled `@example/core` despite `v1` instead of `v2`. This suggests `v1` might not strictly override the rule, but the presence of `generated` is sufficient. Further clarification is needed to confirm whether `v1` should be excluded or included in `@example/core` conditions.
- **Test File Extensions**: Files ending in `.test.ts` (e.g., H03) are assigned to `@example/payments`, while `.py` files (e.g., H02) are assigned to `@example/sdk-tooling`. This implies that file extension (`py` vs. `ts`) influences team ownership, but the exact rule for `.test.ts` files remains unclear.