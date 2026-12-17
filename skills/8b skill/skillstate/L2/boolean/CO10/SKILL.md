

{
  "conditions": [
    {
      "fact": "b AND f",
      "label": "@example/sdk-tooling"
    },
    {
      "fact": "a",
      "label": "@example/payments"
    },
    {
      "fact": "c OR e OR d",
      "label": "@example/core"
    }
  ],
  "default": "@example/quality",
  "uncertainty": "Paths in `sdk/src/payments/` or `sdk/tests/payments/` with nested `v2`/`models` may conflict with `generated`/`models`/`v2` conditions. The correct team for such paths depends on explicit rules for nested directories."
}