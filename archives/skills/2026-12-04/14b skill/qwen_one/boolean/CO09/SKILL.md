

### Skill: Team Assignment Based on File Path Patterns

**Guidance:**  
Assign team labels based on the following priority rules derived from the historical data:

1. **Payments Team (`@example/payments`)**  
   - **If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., `a` is true)** and **does not contain `generated` or `models`** in any directory, label as `@example/payments`.  
   - *Examples:*  
     - `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` (H01)  
     - `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` (H04)  

2. **Quality Team (`@example/quality`)**  
   - **If the path contains `generated` and `models`** in any directory **and is in `sdk/tests/`**, label as `@example/quality`.  
   - *Examples:*  
     - `sdk/tests/orders/v2/generated/models/dispatch.test.ts` (H07)  
     - `sdk/tests/orders/v1/generated/models/dispatch.test.ts` (H14)  

3. **SDK-Tooling Team (`@example/sdk-tooling`)**  
   - **If the path contains `generated`** in any directory **and is in `sdk/tests/` or `sdk/src/`**, and **does not contain `models`**, label as `@example/sdk-tooling`.  
   - *Examples:*  
     - `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` (H06)  
     - `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` (H17)  

4. **Core Team (`@example/core`)**  
   - **If the path is in `sdk/src/orders/` and contains `models`** (not `generated`), label as `@example/core`.  
   - *Examples:*  
     - `sdk/src/orders/v2/custom/models/dispatch.py` (H19)  

---

### Unresolved Alternatives:  
- **Contradictions in `@example/payments` under `tests/payments/v1`** (e.g., H02 vs H04): The presence of `.py` vs `.test.ts` (fact `f`) may influence the label, but this is not explicitly defined in the rules.  
- **Generated models in `sdk/src/payments/`** (e.g., H13) are labeled as `@example/payments`, but similar paths in `sdk/tests/payments/` (e.g., H08) are labeled incorrectly as `@example/quality`. This suggests a potential ambiguity in how `generated` and `models` interact with the `a` condition.  

Use the above rules as a priority framework, and resolve ambiguities by checking for deeper path components or filename extensions if needed.