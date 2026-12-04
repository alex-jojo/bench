---
name: CO-co07-h17
description: |
  Skill: Path Ownership Determination for SDK Modules
---

### Skill: Path Ownership Determination for SDK Modules

**Observations from Trajectory H17:**
- Path: `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts`
- Submitted label: `@example/quality` (incorrect)
- Correct label: `@example/payments`

**Key Rules Applied:**
1. **Condition a** (highest priority): The path starts with `sdk/tests/payments/`, so the module is **payments**. This overrides other conditions like the presence of `v2` or test files.
2. **Condition b** (path starts with `sdk/tests/`) is also true, but it is **not prioritized** over condition a.
3. **Condition d** (presence of `v2`) and **condition f** (file ends with `.test.ts`) are irrelevant here because condition a is the first true condition.

**Unresolved Alternatives:**
- If the path had **not** started with `sdk/tests/payments/` (e.g., `sdk/src/other_module/v2/...`), the team would depend on other conditions (e.g., `v2` might map to `@example/sdk-tooling`).
- The presence of `v2` in this case is a **red herring** and does not override the `payments` module determination.

**Instance-Specific Guidance:**
- Always prioritize **condition a** when the path begins with `sdk/src/payments/` or `sdk/tests/payments/`. The filename, nested directories, or test markers (like `.test.ts`) do **not** override this.
- If the path does **not** satisfy condition a, evaluate `v2` or `models` directories for `@example/sdk-tooling`, and `.py` files for `@example/core`. Default to `@example/quality` only if none apply.
