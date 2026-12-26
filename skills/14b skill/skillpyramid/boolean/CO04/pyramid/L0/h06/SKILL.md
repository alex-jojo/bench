---
name: CO-co04-h06
description: |
  **Skill Induction:**
---

**Skill Induction:**

- **Observation:** The path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` triggered `@example/sdk-tooling` as the correct label.
- **Key Facts Identified:**
  - `b` (starts with `sdk/tests/`) is **true**.
  - `c` (`generated` in path) and `e` (`models` in path) are **true**.
  - `f` (ends with `.py`) is **false**.
- **Condition Mapping:**
  - **Condition 1:** If `a` (path immediately after `sdk/src/` or `sdk/tests/` is `payments`) → `@example/payments`.
  - **Condition 2:** If `b` **and** (`c` OR `d` OR `e`) → `@example/sdk-tooling`.
  - **Condition 3:** If `f` (ends with `.py`) → `@example/core`.
  - **Default:** `@example/quality`.
- **Evidence:** The example satisfies **Condition 2** (`b` and `c`/`e`), leading to `@example/sdk-tooling`. This rules out other labels (e.g., `@example/payments` for `a`, `@example/core` for `f`).
- **Unresolved Alternatives:** No other observations are provided to confirm or refute the exact ordering of conditions or the role of `d` (`v2`). However, the example supports the hypothesis that `b` combined with `c`/`e` triggers `sdk-tooling`.

**Instance-Specific Guidance:**  
For files in `sdk/tests/` with `generated`, `v2`, or `models` in their path (at any depth), assign to `@example/sdk-tooling`. If none of these conditions apply, fall back to `@example/quality`.
