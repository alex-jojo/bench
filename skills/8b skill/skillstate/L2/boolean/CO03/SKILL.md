

{
  "conditions": [
    {
      "fact": "b",
      "label": "@example/quality"
    },
    {
      "fact": "a",
      "label": "@example/payments"
    },
    {
      "fact": "e",
      "label": "@example/core"
    }
  ],
  "default": "@example/sdk-tooling",
  "uncertainty": "The condition using 'd' (v2) and 'c' (generated) is omitted, leading to potential misclassification for paths with v2 in test directories. The default label '@example/sdk-tooling' may not fully resolve ambiguity in edge cases involving 'generated' or 'v2' directories outside the specified conditions."
}