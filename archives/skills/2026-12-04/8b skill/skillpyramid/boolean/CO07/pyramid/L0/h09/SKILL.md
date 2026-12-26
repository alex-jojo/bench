---
name: CO-co07-h09
description: |
  The observation establishes that when a path starts with `sdk/tests/payments/`, the correct team is `@example/payments` (condition a). The submitted label `@example/sdk-tooling` was incorrect, ruling out that option. However, the presence of `generated` (condition c) and `models` (condition e) in the path does not override condition a, as conditions are evaluated in order. This example confirms that condition a takes precedence over other rules when met. An untested possibility is whether deeper directory structures (e.g., `v1/generated/models`) could affect the outcome, but the current evidence does not address this.
---

The observation establishes that when a path starts with `sdk/tests/payments/`, the correct team is `@example/payments` (condition a). The submitted label `@example/sdk-tooling` was incorrect, ruling out that option. However, the presence of `generated` (condition c) and `models` (condition e) in the path does not override condition a, as conditions are evaluated in order. This example confirms that condition a takes precedence over other rules when met. An untested possibility is whether deeper directory structures (e.g., `v1/generated/models`) could affect the outcome, but the current evidence does not address this. 

**Skill**: When a path starts with `sdk/tests/payments/`, the team is `@example/payments`. Conditions like `generated` or `models` in subdirectories do not override this rule. Feedback invalidates `@example/sdk-tooling` for this case.
