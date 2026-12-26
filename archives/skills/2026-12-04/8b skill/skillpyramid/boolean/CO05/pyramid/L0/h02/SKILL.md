---
name: CO-co05-h02
description: |
  The observation indicates that the path `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` does not meet any of the three conditions (a, b, or c/d/e). The default label is therefore applied, which maps to `@example/core`. The submitted label `@example/sdk-tooling` was incorrect, confirming that the correct team is `@example/core` in this case.
---

The observation indicates that the path `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` does not meet any of the three conditions (a, b, or c/d/e). The default label is therefore applied, which maps to `@example/core`. The submitted label `@example/sdk-tooling` was incorrect, confirming that the correct team is `@example/core` in this case.

**Skill**: When a file path does not satisfy conditions a (payments directory), b (tests directory), or c/d/e (generated/v2/models directories), the default team is `@example/core`. This aligns with the example where the absence of these markers defaults to core ownership. However, alternative explanations (e.g., v1 being a versioned SDK tooling directory) remain untested.
