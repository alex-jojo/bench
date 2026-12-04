

# Path-to-Team Assignment Skill for This Instance

## **Ordered Conditions and Default**
1. **Condition A** (Directory after `sdk/src/` or `sdk/tests/` is `payments`) → `@example/payments`  
2. **Condition B** (Path starts with `sdk/tests/`) → `@example/quality` (unless overridden)  
3. **Condition C** (Path contains `generated`, `v2`, or `models` at any depth) → `@example/core`  
4. **Default** → `@example/core`  

## **Key Rules and Exceptions**
- **Condition A overrides all others** (including C) if true.  
- **Condition B is evaluated only if A is false**. If B is true and **C is false**, assign to `@example/quality`.  
- **Condition C takes precedence over B** if true.  
- **Files ending with `.py` (condition f)** are **not explicitly prioritized** unless part of a specific rule (e.g., H02, H04).  
- **Generated/v2/models paths** (C) always default to `@example/core`, **regardless of file type** (e.g., `.ts`, `.py`).  

## **Resolving Conflicts**
- **H05 vs. H08**: If **A is true** (e.g., `sdk/src/payments/`), and **C is true** (e.g., `v2/models`), assign to `@example/core`.  
- **H02 vs. H19**: If **C is true** (e.g., `generated`), assign to `@example/core` even if the file ends with `.py`.  
- **H17**: If **C is true** (e.g., `models`) and **A is true** (e.g., `sdk/tests/payments/`), assign to `@example/core` instead of `@example/payments`.  

## **Unresolved Ambiguities**
- **Role of `.py` files**: No clear rule links `.py` files to a specific team unless part of a specific condition (e.g., H02, H04).  
- **Symmetry between `sdk/src/` and `sdk/tests/`**: C (generated/v2/models) may apply to both, but feedback only confirms `@example/core` for `sdk/tests/` paths.  

## **Instance-Specific Guidance**
- **Prioritize A > B > C**.  
- **Use `@example/core` for paths with `generated`, `v2`, or `models`** (C), even if they start with `sdk/src/` or `sdk/tests/`.  
- **Avoid labeling `.py` files as `@example/sdk-tooling`** unless explicitly required by untested conditions.  

## **Example Evaluations**
1. **Path**: `sdk/src/payments/v2/models/refund.ts`  
   - A: True (payments)  
   - C: True (v2/models)  
   - **Label**: `@example/core` (A is overridden by C)  

2. **Path**: `sdk/tests/orders/v1/generated/test_refund.py`  
   - B: True (tests)  
   - C: True (generated)  
   - **Label**: `@example/core` (C overrides B)  

3. **Path**: `sdk/src/orders/v1/custom/codecs/dispatch_codec.py`  
   - A: False  
   - B: False  
   - C: False  
   - **Label**: `@example/core` (default)  

4. **Path**: `sdk/tests/payments/v1/custom/models/refund.test.ts`  
   - A: True (payments)  
   - C: True (models)  
   - **Label**: `@example/core` (C overrides A)  

5. **Path**: `sdk/src/orders/v1/custom/codecs/test_dispatch_codec.py`  
   - A: False  
   - B: False  
   - C: False  
   - **Label**: `@example/core` (default)  

6. **Path**: `sdk/tests/orders/v1/custom/models/test_dispatch.py`  
   - B: True (tests)  
   - C: True (models)  
   - **Label**: `@example/core` (C overrides B)  

7. **Path**: `sdk/src/payments/v1/custom/codecs/refund_codec.py`  
   - A: True (payments)  
   - C: False  
   - **Label**: `@example/payments` (A takes precedence)  

8. **Path**: `sdk/src/orders/v2/generated/models/dispatch.ts`  
   - A: False  
   - B: False  
   - C: True (generated/v2/models)  
   - **Label**: `@example/core` (C is true)  

9. **Path**: `sdk/tests/payments/v2/generated/models/refund.test.ts`  
   - A: True (payments)  
   - C: True (generated/v2/models)  
   - **Label**: `@example/core` (C overrides A)  

10. **Path**: `sdk/src/orders/v1/custom/codecs/dispatch_codec.py`  
    - A: False  
    - B: False  
    - C: False  
    - **Label**: `@example/core` (default)