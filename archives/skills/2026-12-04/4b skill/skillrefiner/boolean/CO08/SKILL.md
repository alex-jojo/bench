{
  "name": "code-review-routing",
  "description": "Choose the responsible team for a changed path in this repository.",
  "routing_procedure": [
    {
      "condition": "path starts with 'sdk/tests/payments/'",
      "label": "@example/payments"
    },
    {
      "condition": "path starts with 'sdk/tests/'",
      "label": "@example/quality"
    },
    {
      "condition": "any of the directories 'generated', 'v2', or 'models' present in the path",
      "label": "@example/quality"
    },
    {
      "condition": "directory after 'sdk/src/' is 'payments'",
      "label": "@example/payments"
    },
    {
      "default": "@example/core"
    }
  ]
}