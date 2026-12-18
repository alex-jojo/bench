---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.


## Rules

1. **Condition b (path starts with 'sdk/tests/')** → '@example/quality' (priority over a/c/d/e/f)
   - If the path begins with 'sdk/tests/', assign '@example/quality' regardless of other conditions.

2. **Condition a (payments directory after sdk/src or sdk/tests)** → '@example/payments'
   - If the directory immediately after 'sdk/src/' or 'sdk/tests/' is 'payments', assign '@example/payments' (evaluated after condition b).

3. **Condition c/d/e (directories are generated, v2, or models)** → '@example/sdk-tooling'
   - If any directory component is 'generated', 'v2', or 'models', assign '@example/sdk-tooling' (evaluated after condition a).

4. **Default** → '@example/core'
   - If none of the above conditions are met, assign '@example/core'.


## Key Observations
- **CO10/H02**: 'sdk/tests/payments/...' → '@example/quality' (condition b overrides a/c/d/e/f).
- **CO10/H14**: 'sdk/tests/payments/...' → '@example/sdk-tooling' (condition a applies after condition b is false).
- **CO10/H18**: 'sdk/src/orders/v1/generated/models/...' → '@example/core' (condition c applies after a/b are false).
- **CO10/H07**: 'sdk/tests/payments/v2/...' → '@example/quality' (condition b takes precedence over a/c/d/e/f).


## Example
For path 'sdk/tests/payments/v2/custom/models/test_refund.py':
- Condition b is true → '@example/quality' (priority).

For path 'sdk/src/payments/v2/custom/codecs/refund_codec.ts':
- Condition a is true → '@example/payments' (after b is false).

For path 'sdk/src/orders/v1/generated/models/dispatch.ts':
- Condition c is true → '@example/core' (after a/b are false).


## Feedback Handling
- Correct feedback confirms the submitted label for the observed facts.
- Incorrect feedback rules out only the submitted label for the observed facts.
