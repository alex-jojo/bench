

# Merged Skill for Path-to-Team Assignment

**Core Rule:**  
Evaluate conditions in this **strict order**, using the **first true condition**. If none apply, use the **default**.  

---

## **Condition 1 (Priority 1):**  
**If** the path starts with `sdk/src/payments/` **or** `sdk/tests/payments/` (condition **a** is true), **assign to** `@example/payments`.  
- **Example:** `sdk/src/payments/v2/models/refund.py` → `@example/payments`  
- **Override:** Even if the path contains `generated`, `v2`, `models`, or ends with `.py` (conditions **c**, **d**, **e**, **f**), **a** takes precedence.  

**Unresolved Conflict:**  
- Trajectory **H13/H14** suggests that `sdk/tests/payments/...` with `.py` files might map to `@example/sdk-tooling` instead of `@example/payments`. This contradicts the majority of sources (H01, H03, H08, H20) which prioritize **a** unconditionally.  

---

## **Condition 2 (Priority 2):**  
**If** the path starts with `sdk/tests/` (condition **b** is true) **and** contains `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**), **assign to** `@example/quality`.  
- **Example:** `sdk/tests/payments/v2/models/test_refund.py` → `@example/quality`  
- **Note:** This overrides **condition 3** (generated/v2/models + .py → sdk-tooling) and **default**.  

**Unresolved Conflict:**  
- Trajectory **H10/H16** implies that `sdk/tests/` paths with `generated`/`v2`/`models` map to `@example/quality`, while **H14** suggests `sdk/tests/payments/` with `.py` might map to `@example/sdk-tooling`.  

---

## **Condition 3 (Priority 3):**  
**If** the path contains `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**) **and** the filename ends with `.py` (condition **f**), **assign to** `@example/sdk-tooling`.  
- **Example:** `sdk/src/orders/v2/generated/models/dispatch.py` → `@example/sdk-tooling`  
- **Note:** This overrides **default** but is **after** **condition 2** (test files with generated/v2/models → quality).  

**Unresolved Conflict:**  
- Trajectory **H04/H18** shows that `generated`/`models` + `.py` files in `sdk/src/` were incorrectly labeled `@example/sdk-tooling`, but feedback suggests the correct label might be `@example/core`. This contradicts **condition 3**.  

---

## **Default (Last Resort):**  
If none of the above apply, **assign to** `@example/core`.  
- **Example:** `sdk/src/orders/v1/custom/codecs/dispatch.ts` → `@example/core`  

---

## **Instance-Specific Guidance**  
1. **Always prioritize condition 1 (a)** for `sdk/src/payments/` or `sdk/tests/payments/` paths.  
2. **For test files (`sdk/tests/`)**, check for `generated`/`v2`/`models` (condition 2) before evaluating `.py` files (condition 3).  
3. **Avoid assuming** that `generated`/`v2`/`models` + `.py` always map to `@example/sdk-tooling` (H04/H18 conflict).  
4. **Document conflicts** where sources disagree (e.g., H13/H14 vs. H01/H08).  

---

## **Unresolved Alternatives**  
- **H13/H14 vs. H01/H08:** Does `sdk/tests/payments/...` with `.py` map to `@example/payments` or `@example/sdk-tooling`?  
- **H04/H18 vs. H17/H19:** Does `generated`/`v2`/`models` + `.py` map to `@example/sdk-tooling` or `@example/core`?  
- **H10/H16 vs. H14:** Does `sdk/tests/` with `generated`/`v2`/`models` map to `@example/quality` or `@example/sdk-tooling`?  

--- 

**Final Note:**  
This skill prioritizes **a** > **b** > **c/d/e/f** > **default**, but unresolved conflicts require further empirical validation.