

# Combined Decision Procedure for File Ownership Assignment

## Priority Order of Conditions
1. **Condition a**: The directory immediately after `sdk/src/` or `sdk/tests/` is `payments`.  
   - **Label**: `@example/payments`  
   - **Override Rule**: If `a` is true, it **always** takes precedence over all other conditions **unless** the file is a `.py` file **and** contains `generated`, `v2`, or `models` (conditions `c`, `d`, or `e`). In such cases, assign to `@example/core` (see H15).  

2. **Condition b**: The path starts with `sdk/tests/`.  
   - **Label**: `@example/quality` (default if no other conditions apply)  
   - **Override Rule**:  
     - If `b` is true **and** the path contains `generated`, `v2`, or `models` (conditions `c`, `d`, or `e`), assign to:  
       - `@example/sdk-tooling` if the file is **not** a `.py` (H11, H13).  
       - `@example/core` if the file **is** a `.py` (H16, H15).  

3. **Conditions c, d, e**: Any directory component is `generated`, `v2`, or `models`.  
   - **Label**:  
     - `@example/sdk-tooling` if the file is **not** a `.py` (H11, H13).  
     - `@example/core` if the file **is** a `.py` (H15, H16, H17).  
   - **Override Rule**: These conditions **only apply if condition a is false**.  

4. **Default**: If none of the above conditions apply, assign to `@example/core`.  

---

## Key Exceptions and Overrides
- **When `a` is true** (payments module):  
  - If the file ends with `.py` **and** contains `generated`, `v2`, or `models` → `@example/core` (H15).  
  - Otherwise → `@example/payments`.  

- **When `b` is true** (test path):  
  - If the path contains `generated`, `v2`, or `models`:  
    - `.py` → `@example/core` (H16, H15).  
    - Non-`.py` → `@example/sdk-tooling` (H11, H13).  
  - If no `generated`, `v2`, or `models` → `@example/quality` (H10, H05).  

- **When `c`, `d`, or `e` are true**:  
  - `.py` → `@example/core` (H15, H16, H17).  
  - Non-`.py` → `@example/sdk-tooling` (H11, H13).  
  - Only applies if `a` is **not** true.  

---

## Unresolved Conflicts
- **Conflict between `@example/core` and `@example/sdk-tooling` for test paths**:  
  - H11/H13: `generated`/`v2`/`models` in test paths → `@example/sdk-tooling` (if not `.py`).  
  - H16: `generated`/`v2` in test paths with `.py` → `@example/core`.  
  - H05: Test paths without `generated`/`v2` → `@example/quality`.  

- **Conflict in non-test paths with `generated`/`v2`/`models`**:  
  - H18: Assign to `@example/sdk-tooling` regardless of file type.  
  - H15/H17: Assign to `@example/core` if the file is a `.py`.  

---

## Instance-Specific Guidance
- **Prioritize `a` (payments module)** first. If true, assign to `@example/payments` **unless** the file is a `.py` and contains `generated`/`v2`/`models`.  
- **For test paths (`b`)**, check for `generated`/`v2`/`models`. If present:  
  - `.py` → `@example/core`.  
  - Non-`.py` → `@example/sdk-tooling`.  
- **For non-test paths without `a`**, check for `generated`/`v2`/`models`:  
  - `.py` → `@example/core`.  
  - Non-`.py` → `@example/sdk-tooling`.  
- **Default to `@example/core`** if no conditions apply.  

---

## Example Trajectory Mapping
- **Path**: `sdk/src/payments/v2/generated/models/refund_codec.py`  
  - **a** is true, **f** is true, **c**/**d**/**e** are true → `@example/core` (H15).  

- **Path**: `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py`  
  - **b** is true, **c**/**d** are true, **f** is true → `@example/core` (H16).  

- **Path**: `sdk/tests/payments/v2/models/refund.test.ts`  
  - **a** is true, **b** is true, **d**/**e** are true, **f** is false → `@example/payments` (H08).  

- **Path**: `sdk/src/orders/v2/custom/models/dispatch.py`  
  - **a** is false, **d**/**e** are true, **f** is true → `@example/core` (H17).  

- **Path**: `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts`  
  - **b** is true, **c**/**d**/**e** are false → `@example/quality` (H10).  

--- 

**Note**: This rule set resolves most conflicts based on the majority of sources, but unresolved cases (e.g., `@example/quality` vs. `@example/core` for non-`.py` test paths) require further data.