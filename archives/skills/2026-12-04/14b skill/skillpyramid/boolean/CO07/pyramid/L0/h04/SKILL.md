---
name: CO-co07-h04
description: |
  Provisional Skill for File Ownership Determination
---

### Provisional Skill for File Ownership Determination

**Observations from Example H04:**
- The path `sdk/src/payments/v1/custom/models/refund.py` includes:
  - A `models` directory (satisfies **e**).
  - A `.py` filename (satisfies **f**).
  - The directory after `sdk/src/` is `payments` (satisfies **a**).
- The submitted label `@example/payments` was **incorrect**, indicating that **e AND f** took precedence over **a** in the condition hierarchy.

**Derived Rule:**
If a file's path contains a `models` directory component **and** ends with `.py`, it is owned by the **quality** team (`@example/quality`), regardless of its position under `sdk/src/payments`.

**Unresolved Alternatives:**
- The example does not confirm whether `@example/sdk-tooling` or `@example/core` would apply in cases where **e AND f** are false but **a** is true.
- The exact ordering of conditions (e.g., whether **e AND f** overrides **a**) is inferred from the feedback, but further examples are needed to confirm this rule universally.

**Instance-Specific Guidance:**
- Prioritize **e AND f** (models + .py) for quality team ownership.
- Use **a** (sdk/src/payments) as a fallback if **e AND f** are not met.
- Default to `@example/sdk-tooling` or `@example/core` only if neither **a** nor **e AND f** apply.
