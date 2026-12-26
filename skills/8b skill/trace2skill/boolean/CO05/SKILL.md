---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Split the path into components. 2. Check conditions in order: a → b → (c/d/e). 3. Apply the first true condition's team. 4. If all false, use the default team @example/core. 

   - **Condition a**: Directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` → @example/payments
   - **Condition b**: Path starts with `sdk/tests/` → @example/quality
   - **Conditions c/d/e**: Any directory component is `generated`, `v2`, or `models` at any depth → @example/sdk-tooling
   - **Default**: No higher-priority conditions match → @example/core (filename ends with `.py`)

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Mapping
- **a (payments directory)**: `sdk/src/payments/` or `sdk/tests/payments/` → @example/payments (e.g., `sdk/src/payments/v1/custom/models/refund.py`)
- **b (sdk/tests/)**: Paths starting with `sdk/tests/` → @example/quality (e.g., `sdk/tests/orders/v1/generated/models/dispatch.test.ts`)
- **c/d/e (generated/v2/models)**: Any occurrence of these directories at any depth → @example/sdk-tooling (e.g., `sdk/src/orders/v2/generated/codecs/dispatch_codec.py`)
- **Default**: No a/b/c/d/e matches → @example/core (e.g., `sdk/src/orders/v1/custom/models/dispatch.ts`)

### Key Rule
Directories like `generated`/`v2`/`models` only influence ownership if they are part of the combined c/d/e check and higher-priority conditions (a/b) are false.

## References
Consult a linked note when applicable to the current path.
