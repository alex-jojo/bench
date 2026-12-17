

{
  "conditions": [
    {
      "fact": "a",
      "label": "@example/payments"
    },
    {
      "fact": "b",
      "label": "@example/quality"
    },
    {
      "fact": "c OR d OR e OR f",
      "label": "@example/sdk-tooling"
    }
  ],
  "default": "@example/core",
  "uncertainty": "The inclusion of 'f' (filename ends with .py) in the third condition may lead to over-prioritization of SDK-tooling for paths with .py files but no other markers. This conflicts with observed cases where .py files in non-core directories (e.g., `sdk/src/payments/`) should be assigned to `@example/payments`."
}