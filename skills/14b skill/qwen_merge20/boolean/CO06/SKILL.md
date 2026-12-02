

# Path-to-Team Mapping Skill for This Instance

## **Decision Procedure**
Evaluate conditions in this order. The first matching condition determines the team label.

1. **Condition a (Payments Module)**  
   - **If** the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), **assign** `@example/payments`.  
   - **Overrides**: This rule takes precedence over all other conditions, including `generated`, `v2`, or `tests` directories.  
   - **Example**:  
     - `sdk/src/payments/v2/generated/refund_codec.py` → `@example/payments`  
     - `sdk/tests/payments/models/refund.test.ts` → `@example/payments`  

2. **Condition b (Test Files)**  
   - **If** the path starts with `sdk/tests/` **and** condition a is false, **assign** `@example/quality`.  
   - **Example**:  
     - `sdk/tests/orders/v1/models/test_dispatch.py` → `@example/quality`  

3. **Condition c/d/e/f (Generated/Versioning/Models/Python Files)**  
   - **If** the path contains `generated`, `v2`, or `models` **and** the filename ends with `.py` (i.e., `c OR d OR e` AND `f`), **assign** `@example/sdk-tooling`.  
   - **Example**:  
     - `sdk/src/orders/v2/generated/models/dispatch.py` → `@example/sdk-tooling`  

4. **Condition b AND c (Test Files + Generated)**  
   - **If** the path starts with `sdk/tests/` **and** contains `generated` (i.e., `b` AND `c`), **assign** `@example/core`.  
   - **Example**:  
     - `sdk/tests/orders/v1/generated/models/test_dispatch.py` → `@example/core`  

5. **Default Rule**  
   - **If** none of the above conditions match, **assign** `@example/core`.  

---

## **Key Exceptions & Unresolved Conflicts**
- **H12 Contradiction**:  
  - Path: `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts`  
  - Contains `v2` (d) but ends with `.ts` (f is false).  
  - **Submitted label**: `@example/payments` (correct per feedback).  
  - **Conflict**: This contradicts the rule that `v2` (d) without `.py` (f) should default to `@example/core`.  
  - **Resolution**: This case may imply that `v2` alone (without `.py`) is not sufficient to trigger `@example/sdk-tooling` or `@example/core`. Further data is needed to clarify the role of `v2` in non-Python files.  

- **H11 Contradiction**:  
  - Path: `sdk/tests/payments/...`  
  - **Submitted label**: `@example/quality` (incorrect).  
  - **Resolution**: Confirmed that `@example/payments` is correct for paths starting with `sdk/tests/payments/` (condition a overrides condition b).  

- **H14 Rule**:  
  - Path: `sdk/src/payments/v2/custom/models/refund.py`  
  - Contains `v2`, `models`, and ends with `.py` → **assign** `@example/quality`.  
  - **Conflict**: This contradicts the rule that `v2` and `.py` should map to `@example/payments` (H05).  
  - **Resolution**: This suggests that the presence of `models` in `sdk/src/payments/` may override the `v2` and `.py` rule. Further data is needed to confirm this.  

---

## **Instance-Specific Guidance**
- **Prioritize condition a (payments module)** first. It takes precedence over all other conditions.  
- **Avoid defaulting to `@example/core`** for paths starting with `sdk/tests/` unless explicitly required by `b AND c`.  
- **Use `@example/sdk-tooling`** only when `generated`, `v2`, or `models` are present **and** the file is a `.py`.  
- **Unresolved Alternative**: The role of `v2` in non-Python files (e.g., `.ts`) is ambiguous. Clarify with additional examples.  

---

## **Examples**
| Path | Label | Reason |
|------|-------|--------|
| `sdk/src/payments/v2/generated/refund_codec.py` | `@example/payments` | Condition a applies. |
| `sdk/tests/orders/v1/models/test_dispatch.py` | `@example/quality` | Condition b applies (no `payments` in path). |
| `sdk/src/orders/v2/generated/models/dispatch.py` | `@example/sdk-tooling` | Contains `generated`, `models`, and ends with `.py`. |
| `sdk/tests/orders/v1/generated/models/test_dispatch.py` | `@example/core` | Condition `b AND c` applies. |
| `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts` | `@example/payments` | **Conflict**: Correct label contradicts default rules. |