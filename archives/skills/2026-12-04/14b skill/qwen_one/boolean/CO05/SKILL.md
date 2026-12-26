

### Skill: Team Ownership Based on Path Structure

**Guidance:**  
- **Payments Team (`@example/payments`)**:  
  - If the path starts with `sdk/tests/payments` **and** contains the directory `codecs`, label as `@example/payments`.  
  - *Example*: `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` (H09).  

- **SDK-Tooling Team (`@example/sdk-tooling`)**:  
  - If the path is under `payments` (either `sdk/src/payments` or `sdk/tests/payments`) **and** contains `generated` or `custom` in any directory, **and** the version is `v2`, label as `@example/sdk-tooling`.  
  - *Examples*: `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts` (H05), `sdk/src/payments/v2/custom/models/refund.py` (H07).  

- **Core Team (`@example/core`)**:  
  - If the path is under `orders` (either `sdk/src/orders` or `sdk/tests/orders`) **and** contains `custom` in any directory, label as `@example/core`.  
  - *Examples*: `sdk/tests/orders/v1/custom/models/test_dispatch.py` (H08), `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` (H18).  

- **Quality Team (`@example/quality`)**:  
  - If the path is under `tests` and contains `generated` in any directory **and** the version is `v1`, label as `@example/quality`.  
  - *Example*: `sdk/tests/orders/v1/generated/models/dispatch.test.ts` (H16).  

**Unresolved Alternatives:**  
- The rule for `@example/payments` in H09 (path under `orders`, not `payments`) lacks a clear pattern and may require further data.  
- The distinction between `v1` and `v2` for `generated` directories under `payments` or `orders` is critical but not fully explained by all cases.  

**Default:**  
If none of the above apply, default to `@example/core` (e.g., `sdk/src/orders/v1/custom/models/dispatch.ts` (H12)).