

# Final Skill for Path-Based Team Assignment

## Ordered Conditions and Priority

1. **Condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), **assign to `@example/payments`**. This takes precedence over all other conditions.  
   - **Example**: `sdk/src/payments/v2/generated/refund_codec.py` → `@example/payments`  
   - **Exception**: If `generated`, `v2`, or `models` are present **and** the file is not a `.py` file, this rule may be overridden (see below).

2. **Condition c/d/e**: If any directory in the path contains `generated`, `v2`, or `models` at any depth:  
   - **Subcondition f**: If the filename ends with `.py` → assign to `@example/core`.  
   - **Subcondition ¬f**: If the filename does **not** end with `.py` → assign to `@example/sdk-tooling`.  
   - **Example**:  
     - `sdk/src/payments/v2/generated/refund_codec.py` → `@example/core` (due to `.py` and `generated`)  
     - `sdk/src/payments/v2/generated/refund_codec.ts` → `@example/sdk-tooling` (due to `generated` and `.ts`)  

3. **Condition b**: If the path starts with `sdk/tests/` (but not under `payments`) → assign to `@example/quality`.  
   - **Exception**: If `generated`, `v2`, or `models` are present and the file is not a `.py` file, this rule may be overridden (see above).  
   - **Example**: `sdk/tests/orders/v1/custom/models/dispatch.test.ts` → `@example/quality` (unless `generated`/`models` + non-`.py` applies).  

4. **Default**: If none of the above conditions apply → assign to `@example/core`.  

---

## Key Resolutions of Conflicts

- **a vs. c/d/e**:  
  - **a** takes precedence **unless** the file is a non-`.py` file and `generated`/`v2`/`models` are present (e.g., `sdk/src/payments/v2/generated/refund_codec.ts` → `@example/sdk-tooling`).  
  - **a** does **not** override `.py` files with `generated`/`v2`/`models` (e.g., `sdk/src/payments/v2/generated/refund_codec.py` → `@example/core`).  

- **b vs. c/d/e**:  
  - **b** (test files) takes precedence **unless** `generated`/`v2`/`models` are present and the file is not a `.py` file (e.g., `sdk/tests/orders/v2/generated/dispatch.test.ts` → `@example/sdk-tooling`).  

- **c/d/e vs. f**:  
  - The presence of `generated`/`v2`/`models` **alone** does not override `a` or `b`. It only determines the team based on the file extension:  
    - `.py` → `@example/core`  
    - Non-`.py` → `@example/sdk-tooling`  

---

## Unresolved Alternatives

- **a and c/d/e with .py**:  
  - What if `a` is true, and the file is a `.py` with `generated`/`v2`/`models`? (e.g., `sdk/src/payments/v2/generated/refund_codec.py`)  
  - **Current Rule**: Assign to `@example/core` (due to `.py` and `c/d/e`).  
  - **Unresolved**: Is there a scenario where `a` overrides `c/d/e` even with `.py`? No evidence yet.  

- **b and c/d/e with non-.py**:  
  - What if `b` is true, and the file is non-`.py` with `generated`/`v2`/`models`? (e.g., `sdk/tests/orders/v2/generated/dispatch.ts`)  
  - **Current Rule**: Assign to `@example/sdk-tooling`.  
  - **Unresolved**: Could this fall under `@example/quality` or `@example/core`? No evidence yet.  

- **Default Label**:  
  - The default (`@example/core`) applies only when none of the above conditions are met (e.g., `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts`).  
  - **Unresolved**: Could `@example/sdk-tooling` be a more accurate default in some cases? No evidence yet.  

---

## Instance-Specific Guidance

1. **Check for `a` first**:  
   - If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments` immediately.  
   - **Ignore** deeper directories like `generated`, `v2`, or `models` unless the file is non-`.py`.  

2. **Evaluate `c/d/e` next**:  
   - If `generated`, `v2`, or `models` are present:  
     - If the file ends with `.py` → `@example/core`.  
     - If not → `@example/sdk-tooling`.  

3. **Check for `b`**:  
   - If the path starts with `sdk/tests/` (but not under `payments`):  
     - If `generated`, `v2`, or `models` are present and the file is non-`.py` → `@example/sdk-tooling`.  
     - Otherwise → `@example/quality`.  

4. **Default to `@example/core`**:  
   - If none of the above conditions apply.  

---

## Example Scenarios

1. **`sdk/src/payments/v2/generated/refund_codec.py`**  
   - **a** is true → `@example/payments`?  
   - **But**: `generated` is present and file is `.py` → **Override to `@example/core`**.  

2. **`sdk/tests/payments/v1/custom/codecs/test_refund_codec.py`**  
   - **a** is true → `@example/payments` (overrides `b` and `c/d/e`).  

3. **`sdk/tests/orders/v2/generated/dispatch.ts`**  
   - **b** is true, but `generated` is present and file is `.ts` → `@example/sdk-tooling`.  

4. **`sdk/src/orders/v1/custom/codecs/dispatch_codec.ts`**  
   - None of the conditions apply → `@example/core`.  

---

## Summary

- **a > c/d/e > b > default** in most cases, with exceptions based on file type (`.py` vs. non-`.py`).  
- **a** and **b** are prioritized unless overridden by `c/d/e` and file type.  
- Use this structured order to resolve future path-to-team mappings.