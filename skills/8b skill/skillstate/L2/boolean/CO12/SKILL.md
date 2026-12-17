

{
  "conditions": [
    {
      "fact": "a",
      "label": "@example/payments",
      "description": "If the path contains `payments` as the directory immediately after `sdk/src/` or `sdk/tests/`."
    },
    {
      "fact": "b",
      "label": "@example/quality",
      "description": "If the path starts with `sdk/tests/`."
    },
    {
      "fact": "c",
      "label": "@example/core",
      "description": "If the path contains a directory component named `generated`."
    }
  ],
  "default": {
    "label": "@example/sdk-tooling",
    "description": "If none of the above conditions are met."
  },
  "uncertainty": "Paths containing `v2`, `models`, or `.py` files may require additional rules for accurate classification, as these facts are not explicitly used in the current conditions."
}