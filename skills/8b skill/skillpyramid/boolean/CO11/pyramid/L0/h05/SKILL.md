---
name: CO-co11-h05
description: |
  The observation establishes that paths starting with `sdk/tests/` (condition b) are assigned to `@example/quality`, overriding other potential conditions like `v2` (condition d). This is confirmed by the correct feedback for the example path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts`, where condition b is met first.
---

The observation establishes that paths starting with `sdk/tests/` (condition b) are assigned to `@example/quality`, overriding other potential conditions like `v2` (condition d). This is confirmed by the correct feedback for the example path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts`, where condition b is met first. 

**Skill**: When a path starts with `sdk/tests/`, it is owned by `@example/quality`, even if other conditions (e.g., `v2`) are also true. This precedence ensures consistency in team assignment for test files in the `tests` directory. 

**Unresolved Alternative**: The presence of `v2` (condition d) might suggest a different team (e.g., `@example/sdk-tooling`), but the example shows condition b takes priority. Further observations are needed to confirm if this precedence holds universally. 

**Guidance**: Prioritize condition b for paths in `sdk/tests/`, as it directly maps to the quality team. Verify if other conditions (like `v2`) are ever evaluated after condition b in practice.
