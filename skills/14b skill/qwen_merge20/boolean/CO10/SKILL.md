

# Path-to-Team Assignment Decision Procedure (Instance-Specific)

## **Ordered Conditions and Labels**
Evaluate the following conditions in **strict order**. The first matching condition determines the label.

---

### **1. Condition a (Payments Module)**
- **If the path starts with** `sdk/src/payments/` **or** `sdk/tests/payments/`  
  - **Label:** `@example/payments`  
  - **Priority:** Highest  
  - **Overrides:** All other conditions (including `v2`, `models`, `generated`, or `.py`)  
  - **Evidence:** H01, H03, H08, H12, H20  

---

### **2. Condition (c OR d OR e) AND f**  
- **If the path contains** `generated`, `v2`, or `models` **(at any depth)** **AND** ends with `.py`  
  - **Label:** `@example/sdk-tooling`  
  - **Priority:** Second  
  - **Evidence:** H19 (generated + v2 + .py → tooling)  

---

### **3. Condition (c OR d OR e) (No .py)**  
- **If the path contains** `generated`, `v2`, or `models` **(at any depth)** **but does NOT end with `.py`**  
  - **Label:** `@example/core`  
  - **Priority:** Third  
  - **Evidence:** H04, H18 (generated/models → core)  

---

### **4. Condition b (Test Paths)**  
- **If the path starts with** `sdk/tests/` **but does NOT satisfy condition a or (c OR d OR e)**  
  - **Label:** `@example/quality`  
  - **Priority:** Fourth  
  - **Evidence:** H05, H09, H14 (test paths → quality)  

---

### **5. Default**  
- **If none of the above conditions apply**  
  - **Label:** `@example/core`  
  - **Evidence:** Fallback for unclassified paths (H15, H18)  

---

## **Conflict Resolution Notes**
- **Generated/Models vs. Payments:**  
  - Condition **a** (payments module) **overrides** generated/models directories (H08, H12).  
  - Example: `sdk/src/payments/v2/generated/...` → `@example/payments` (not `@example/core` or `@example/sdk-tooling`).  

- **Test Paths with Generated/Models:**  
  - If a test path (`sdk/tests/...`) contains `generated`, `v2`, or `models` **and** ends with `.py`, use **condition 2** (`@example/sdk-tooling`).  
  - Otherwise, use **condition 4** (`@example/quality`).  

- **Generated/Models in SDK/Tests:**  
  - Example: `sdk/tests/orders/v2/generated/...` → `@example/sdk-tooling` (if ends with `.py`) or `@example/core` (if not).  

- **Unresolved Ambiguities:**  
  - The role of `.py` in non-test paths (e.g., `sdk/src/.../.py`) is unclear (H15).  
  - The exact priority between `generated/models` and `sdk/tests/` in non-test paths is not fully resolved (H04 vs. H19).  

---

## **Example Decision Tree**
1. **Path:** `sdk/src/payments/v2/generated/refund.py`  
   - Matches **condition a** → `@example/payments`  

2. **Path:** `sdk/tests/payments/v2/generated/test_refund.py`  
   - Matches **condition a** → `@example/payments`  

3. **Path:** `sdk/src/orders/v2/generated/refund.py`  
   - Matches **condition 2** → `@example/sdk-tooling`  

4. **Path:** `sdk/src/orders/v2/generated/refund.ts`  
   - Matches **condition 3** → `@example/core`  

5. **Path:** `sdk/tests/orders/v1/custom/models/test_dispatch.ts`  
   - Matches **condition 4** → `@example/quality`  

6. **Path:** `sdk/src/orders/v1/custom/codecs/dispatch_codec.py`  
   - Matches **default** → `@example/core`  

---

## **Instance-Specific Guidance**
- **Prioritize** `payments` directory (condition a) **first**.  
- **Next**, check for `generated`, `v2`, or `models` **and** `.py` (tooling) or `.py` alone (core).  
- **Then**, evaluate `sdk/tests/` paths (quality).  
- **Default to** `@example/core` for all unclassified paths.  

**Unresolved:**  
- Whether `.py` files in non-test paths (e.g., `sdk/src/...`) should default to `@example/core` or `@example/payments` (H15).  
- Whether `generated/models` in test paths with `.py` should map to `@example/sdk-tooling` or `@example/quality` (H19 vs. H02).