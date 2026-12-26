

### Skill: Determine Team Ownership Based on File Path

**Guidance:**  
- **@example/sdk-tooling**:  
  - If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, and contains `generated`, `models`, `v2`, or ends with `.py`, `.test.ts`, or `.ts` (conditions c, d, e, f).  
  - **Examples**:  
    - `sdk/src/payments/v2/custom/models/refund.py` (H07, H14)  
    - `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts` (H05)  

- **@example/core**:  
  - If the path starts with `sdk/src/orders/` or `sdk/tests/orders/`, and contains `custom` (not `generated`/`models`/`v2`).  
  - **Examples**:  
    - `sdk/src/orders/v1/custom/models/dispatch.ts` (H12)  
    - `sdk/tests/orders/v1/custom/models/test_dispatch.py` (H08)  

- **@example/quality**:  
  - If the path starts with `sdk/tests/orders/` and contains both `generated` and `models`.  
  - **Example**:  
    - `sdk/tests/orders/v1/generated/models/dispatch.test.ts` (H16)  

- **@example/payments**:  
  - **Unclear pattern**. One exception: `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` (H09) was labeled `@example/payments`, but this may be an outlier or require additional context.  

**Unresolved Alternatives**:  
- The rule for `@example/payments` is ambiguous. H09 contradicts the expected pattern (path under `orders`, not `payments`).  
- The distinction between `@example/core` and `@example/sdk-tooling` for `payments` paths depends on the presence of `generated`, `models`, `v2`, or file extensions, but exceptions exist (e.g., H01, H04).  

**Caveats**:  
- Always prioritize the directory immediately after `sdk/src/` or `sdk/tests/` (e.g., `payments` vs. `orders`) as the primary determinant.  
- Generated/model/v2 paths in `tests` often map to `@example/sdk-tooling` for `payments` or `@example/quality` for `orders`.