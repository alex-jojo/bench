

# Path-to-Team Mapping Decision Procedure

## Priority Conditions & Team Assignments

1. **Immediate `payments` Module Check**  
   If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**), assign to **@example/payments**.  
   - **Example**: `sdk/tests/payments/v2/generated/models/refund_codec.test.ts` → **@example/payments** (H07, H18).  
   - **Exception**: If the path contains `generated`, `v2`, or `models` (conditions **c**, **d**, **e**), this rule is **overridden** by the next priority (H14, H19).

2. **Generated, v2, or models Directory Check**  
   If any directory component is `generated`, `v2`, or `models` (conditions **c**, **d**, **e**), proceed to:  
   - **a. File Type Check**  
     - If the file ends with `.py` (condition **f**): Assign to **@example/sdk-tooling**.  
       - **Example**: `sdk/src/orders/v2/generated/models/dispatch.py` → **@example/sdk-tooling** (H04).  
     - If the file does **not** end with `.py`: Assign to **@example/core**.  
       - **Example**: `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` → **@example/core** (H19).  

   - **b. Exception for Test Paths**  
     - If the path starts with `sdk/tests/` (condition **b**) and contains `generated`, `v2`, or `models` (conditions **c**, **d**, **e**):  
       - If the file is **not** `.py`: Assign to **@example/quality** (H15, H20).  
       - If the file **is** `.py`: Assign to **@example/sdk-tooling** (H02, H04).  

3. **Test Path Check**  
   If the path starts with `sdk/tests/` (condition **b**) and **does not** contain `generated`, `v2`, or `models` (conditions **c**, **d**, **e**): Assign to **@example/quality**.  
   - **Example**: `sdk/tests/orders/v1/custom/models/test_dispatch.py` → **@example/quality** (H12, H17).  

4. **Default Assignment**  
   If none of the above conditions apply: Assign to **@example/core**.  

---

## Key Exceptions & Conflicts

- **`payments` Module vs. Generated/v2/models**:  
  - Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` are **overridden** by the presence of `generated`, `v2`, or `models` (H14, H19).  
  - **Example**: `sdk/src/payments/v2/...` → **@example/sdk-tooling** (H14).  

- **Test Paths with `generated`, `v2`, or `models`**:  
  - `.py` files in `sdk/tests/` with these directories → **@example/sdk-tooling** (H02, H04).  
  - Non-`.py` files in `sdk/tests/` with these directories → **@example/quality** (H15, H20).  

- **File Extension Priority**:  
  - `.py` files are prioritized for **@example/sdk-tooling** if `generated`, `v2`, or `models` are absent (H02).  
  - Non-`.py` files are prioritized for **@example/quality** or **@example/core** based on directory components (H15, H19).  

---

## Unresolved Ambiguities

- **Generated Alone**:  
  - Does `generated` alone map to **@example/core** or **@example/sdk-tooling**?  
    - **H01** suggests **@example/core** (`.py` file).  
    - **H03** suggests **@example/sdk-tooling** (`.ts` file).  
    - **H19** suggests **@example/core** (`.ts` file).  
    - **Conclusion**: File type (`.py`/`.ts`) and presence of `v2`/`models` may influence the outcome.  

- **`models` in `sdk/tests/`**:  
  - Does `models` in `sdk/tests/` always map to **@example/quality**?  
    - **H17** confirms this, but **H15** introduces exceptions based on file type.  

- **`v2` in `sdk/src/payments/`**:  
  - Does `v2` override `payments` module?  
    - **H14** confirms **@example/sdk-tooling**.  

---

## Final Guidance

1. **Start with `payments` check** (condition **a**).  
2. **Check for `generated`, `v2`, or `models`** (conditions **c**, **d**, **e**).  
3. **Evaluate file type** (condition **f**) to resolve between **@example/core**, **@example/sdk-tooling**, or **@example/quality**.  
4. **Default to `@example/core`** only if all other conditions are unmet.  

This structure ensures priority to module-specific rules, followed by directory components, and finally file type or default assignment.