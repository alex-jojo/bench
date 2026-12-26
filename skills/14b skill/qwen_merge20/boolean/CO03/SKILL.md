

# Unified Skill for Path-to-Team Mapping in This Instance

## **Decision Procedure**
Evaluate conditions in **strict order** of precedence. The first true condition determines the team label. If no condition applies, use the **default** (`@example/core`).

---

### **Condition 1: Payments Module (a)**  
**If** the directory immediately after `sdk/src/` or `sdk/tests/` is **exactly `payments`** (e.g., `sdk/src/payments/`, `sdk/tests/payments/`), **regardless of deeper directories** like `v2`, `generated`, or `models`, or file extensions, **assign to** `@example/payments`.  
- **Example**: `sdk/src/payments/v2/generated/refund_codec.ts` → `@example/payments`  
- **Exception**: If this path also satisfies **Condition 5** (see below), the label may be overridden.  

---

### **Condition 2: Test Files with Generated/Model/V2 (b + c/d/e)**  
**If** the path starts with `sdk/tests/` **and** contains any directory component `generated`, `v2`, or `models` (at any depth), **assign to** `@example/sdk-tooling`.  
- **Example**: `sdk/tests/orders/v2/custom/models/test_refund.py` → `@example/sdk-tooling`  
- **Exception**: If this path also satisfies **Condition 5** (see below), the label may be overridden.  

---

### **Condition 3: Generated/V2/Model with .py (c/d/e + f)**  
**If** any directory component is `generated`, `v2`, or `models` **and** the filename ends with `.py`, **assign to** `@example/sdk-tooling`.  
- **Example**: `sdk/src/orders/v2/custom/models/dispatch.py` → `@example/sdk-tooling`  
- **Exception**: If this path also satisfies **Condition 5** (see below), the label may be overridden.  

---

### **Condition 4: Model Directory with Non-.py (e + ¬f)**  
**If** any directory component is `models` **and** the filename does **not** end with `.py`, **assign to** `@example/quality`.  
- **Example**: `sdk/src/orders/v1/custom/models/dispatch.ts` → `@example/quality`  
- **Exception**: If this path also satisfies **Condition 5** (see below), the label may be overridden.  

---

### **Condition 5: Core Default (Unspecified Cases)**  
**If** none of the above conditions apply, **assign to** `@example/core`.  
- **Example**: `sdk/src/non-payments/other/file.ts` → `@example/core`  

---

## **Unresolved Conflicts & Guidance**
1. **Condition 1 (a) vs. Other Conditions**:  
   - Despite conflicts in earlier sources (e.g., H10), **Condition 1 takes precedence** unless explicitly overridden by **Condition 5** (e.g., `generated`, `models`, and `.py` in test paths).  
   - **Example**: `sdk/tests/payments/v2/generated/models/test_refund.py` → `@example/core` (H10) if **Condition 5** applies, but `@example/payments` (H13) if **Condition 1** is prioritized.  

2. **Model Directory Ambiguity**:  
   - `models` directory **with `.py`** → `@example/sdk-tooling` (H09, H11).  
   - `models` directory **without `.py`** → `@example/quality` (H12, H17).  
   - **Conflict**: H18 and H17 suggest `models` → `@example/core` in some contexts. Clarification is needed.  

3. **Generated/V2 in Test Paths**:  
   - `sdk/tests/...` **with** `generated`, `v2`, or `models` → `@example/sdk-tooling` (H05, H11).  
   - `sdk/tests/...` **without** these → `@example/quality` (H15).  

4. **Generated/V2 in Non-Test Paths**:  
   - `sdk/src/...` **with** `generated`, `v2`, or `models` → `@example/sdk-tooling` (H09, H19).  
   - **Exception**: If the path starts with `sdk/src/payments/` (Condition 1), override to `@example/payments`.  

---

## **Final Rule Summary**
1. **Check Condition 1 (a)**: Payments module → `@example/payments`.  
2. **Else, check Condition 2 (b + c/d/e)**: Test paths with `generated`, `v2`, or `models` → `@example/sdk-tooling`.  
3. **Else, check Condition 3 (c/d/e + f)**: `generated`, `v2`, or `models` with `.py` → `@example/sdk-tooling`.  
4. **Else, check Condition 4 (e + ¬f)**: `models` without `.py` → `@example/quality`.  
5. **Else, default to Condition 5**: `@example/core`.  

**Note**: Conflicts in specific edge cases (e.g., `models` with `.py` vs. `@example/core`) require additional feedback to resolve.