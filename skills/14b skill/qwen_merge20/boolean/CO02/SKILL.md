

# Path-to-Team Mapping Skill for This Instance

## **Ordered Conditions and Default**
Evaluate conditions in this sequence. Use the first true condition; otherwise, default to `@example/core`.

---

### **1. Test Files First**  
**If** the path starts with `sdk/tests/` (condition **b**):  
→ Assign to **`@example/quality`**.  
- **Supporting sources**: H06, H08, H10, H14, H15.  
- **Unresolved**: No evidence confirms if `generated`, `v2`, or `models` override this rule.  

---

### **2. Payments Module Priority**  
**Else if** the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition **a**):  
→ Assign to **`@example/payments`**.  
- **Supporting sources**: H07, H09, H13, H20.  
- **Unresolved**: Conflict with H01 (path with `v2`/`models` in `payments` was incorrectly labeled `@example/payments`), but most sources prioritize **a**.  

---

### **3. Generated/Version/Model Directories**  
**Else if** the path contains `generated`, `v2`, or `models` (conditions **c**, **d**, **e**) at any depth:  
→ Assign to **`@example/sdk-tooling`**.  
- **Supporting sources**: H16 (generated → tooling), H12 (v2 → payments *conflict*).  
- **Unresolved**: H19 suggests `models` alone might map to `@example/core` if **a**/**b** are false, but this contradicts H16.  

---

### **4. Python Files**  
**Else if** the filename ends with `.py` (condition **f**):  
→ Assign to **`@example/core`**.  
- **Supporting source**: H17.  
- **Unresolved**: H19 implies `models` in `@example/core` may conflict with this rule.  

---

### **5. Default**  
**Else**:  
→ Assign to **`@example/core`**.  

---

## **Unresolved Conflicts and Exceptions**  
- **Condition a vs. v2/models**:  
  - H01 (payments + v2/models → incorrect `@example/payments`) conflicts with H07/H09 (a takes precedence).  
- **Generated/models ambiguity**:  
  - H16 (generated → tooling) vs. H19 (models → core if **a**/**b** false).  
- **v2 mapping**:  
  - H12 (v2 → payments) contradicts the rule that **a**/**b** override **c**/**d**/**e**.  

---

## **Instance-Specific Guidance**  
- **Prioritize** `sdk/tests/` (quality) > `payments` (a) > `generated`/`v2`/`models` (tooling) > `.py` (core).  
- **Exceptions**:  
  - If **a** is true, ignore **c**/**d**/**e** (even if `v2`/`models` are present).  
  - If **b** is true, ignore **a**/**c**/**d**/**e** (even if `payments` is present).  
- **Unresolved**: Need feedback to clarify `v2`/`models` in `payments` paths (H01) and `models` vs. `generated` mapping (H16/H19).