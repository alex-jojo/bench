

To determine which team owns a file based on its path, the following skill is derived from the observed patterns and feedback in the provided examples:

---

### **Skill: Path-Based Team Ownership Rule**
- **Priority 1**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, and the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, the team is `@example/payments`.
- **Priority 2**: If the path contains the directory `generated` at any depth, the team is `@example/core`.
- **Priority 3**: If the path starts with `sdk/tests/` and includes the directory `v2`, and the filename ends with `.py`, the team is `@example/sdk-tooling`.
- **Default**: If none of the above conditions are met, the team is `@example/quality`.

---

### **Instance-Specific Guidance**
- **Payments Team**: Files in `sdk/src/payments/` or `sdk/tests/payments/` (excluding `generated`) are assigned to `@example/payments`, regardless of other conditions.
- **Core Team**: Files with `generated` in their path (e.g., `sdk/src/payments/v1/generated/...`) are assigned to `@example/core`, even if they are in tests.
- **SDK-Tooling Team**: Test files in `sdk/tests/...` with `v2` in the directory and a `.py` extension are assigned to `@example/sdk-tooling`.
- **Quality Team**: Remaining test files (not in `payments`, not in `generated`, and not matching `v2` + `.py`) are assigned to `@example/quality`.

---

### **Unresolved Alternatives**
- **Ambiguity with `v2` and `.ts` files**: Some test files in `v2` directories with `.ts` extensions (e.g., `sdk/tests/orders/v2/...`) are assigned to `@example/quality`, but the rule does not explicitly differentiate between `.ts` and `.py` in such cases.
- **Edge Cases with `v1`**: Files in `v1` directories (e.g., `sdk/tests/orders/v1/...`) are not explicitly covered by the rule, leading to potential misclassification unless the `generated` or `payments` conditions apply.

This skill is effective for most cases but may require refinement in edge scenarios involving `v1` or mixed extensions.