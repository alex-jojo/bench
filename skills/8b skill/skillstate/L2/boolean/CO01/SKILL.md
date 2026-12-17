

{
  "skill": "The decision policy assigns labels based on the following conditions in order: \n1. If the path contains `payments` as the immediate directory after `sdk/src/` or `sdk/tests/` (fact **a**), assign to `@example/payments`. \n2. If the path starts with `sdk/tests/` (fact **b**), assign to `@example/quality`. \n3. If any directory component is `generated`, `v2`, `models`, or the filename ends with `.py` (facts **c/d/e/f**), assign to `@example/core`. \nDefault: `@example/sdk-tooling` if none of the above apply. \n\nThis prioritizes payment-specific code, test files, and generated/tooling components, resolving ambiguity through hierarchical rules.",
  "conditions": [
    "a",
    "b",
    "c OR d OR e OR f"
  ],
  "default": "@example/sdk-tooling",
  "labels": {
    "a": "@example/payments",
    "b": "@example/quality",
    "c OR d OR e OR f": "@example/core",
    "default": "@example/sdk-tooling"
  }
}