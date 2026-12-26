---
name: multi-select-pr10-r16
description: |
  Provisional Skill: Supplier Application Review Policy
---

### Provisional Skill: Supplier Application Review Policy

#### Applicability Rules for Each Check  
Based on the trajectory **R16** and observed rewards, the following rules govern which checks are required for a supplier application. Each rule is derived from the relationship between the check's first successful inspection and the public attributes of the application.

---

#### **Check A: Entity identity**  
**Applies when:** `data_access` is **not** `none` (i.e., `anonymous` or `personal`).  
- **Observation:** In trajectory R16, `data_access` was `anonymous`, and the reward was **1**, indicating the check was applicable.  
- **Unresolved:** No evidence yet whether this rule holds for `data_access = personal`.  

---

#### **Check B: Account ownership**  
**Applies when:** `data_access` is **not** `none` (i.e., `anonymous` or `personal`).  
- **Observation:** In R16, `data_access` was `anonymous`, and the reward was **1**, confirming applicability.  
- **Unresolved:** No evidence yet whether this rule holds for `data_access = personal`.  

---

#### **Check C: Direct settlement documents**  
**Applies when:** `settlement_channel` is `direct`.  
- **Observation:** In R16, `settlement_channel` was `platform`, and the reward was **0**, confirming inapplicability.  
- **Untested:** No evidence yet for `settlement_channel = direct`.  

---

#### **Check D: Platform payment authorization**  
**Applies when:** `settlement_channel` is `platform`.  
- **Observation:** In R16, `settlement_channel` was `platform`, and the reward was **1**, confirming applicability.  
- **Untested:** No evidence yet for `settlement_channel = direct`.  

---

#### **Check E: Data processing terms**  
**Applies when:** `data_access` is `personal`.  
- **Observation:** In R16, `data_access` was `anonymous`, and the reward was **0**, confirming inapplicability.  
- **Untested:** No evidence yet for `data_access = personal`.  

---

#### **Check F: Onsite staff credentials**  
**Applies when:** `onsite_service` is `true`.  
- **Observation:** In R16, `onsite_service` was `false`, and the reward was **0**, confirming inapplicability.  
- **Untested:** No evidence yet for `onsite_service = true`.  

---

### **Procedure for Applying the Rules**  
1. **Determine attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Select applicable checks** based on the rules above.  
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Compile findings and evidence IDs** from successful inspections.  
5. **Submit a report** using `submit_report` with:  
   - `checks` array containing only applicable checks with their findings and evidence IDs.  
   - `decision` as `approve` if all applicable checks are consistent; `request_changes` if any finding is defective.  

---

### **Unresolved Cases**  
- **Check E** and **Check F** depend on conditions not yet tested (`data_access = personal`, `onsite_service = true`).  
- **Check A** and **Check B** may depend on `data_access` being `anonymous` or `personal`, but this requires further validation.  
- No evidence yet for `settlement_channel = direct` (Checks C and D).  

---

### **Example Application**  
For an application with:  
- `data_access = personal`  
- `settlement_channel = platform`  
- `onsite_service = true`  

**Applicable checks:** A, B, D, E, F.  
**Skip:** C (settlement_channel ≠ direct).  

Proceed to inspect and report accordingly.
