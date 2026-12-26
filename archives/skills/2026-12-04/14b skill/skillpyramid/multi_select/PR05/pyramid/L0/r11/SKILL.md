---
name: multi-select-pr05-r11
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R11)**

1. **Check A (Entity identity)**  
   - **Applicable:** Always required.  
   - **Observation:** Reward = 1 in this case (applicant name matched credential). No attributes explicitly tied to this check.  
   - **Unresolved:** No evidence of inapplicability. May require further testing.

2. **Check B (Account ownership)**  
   - **Applicable:** Always required.  
   - **Observation:** Reward = 1 (account owner mismatch detected). No attributes explicitly tied to this check.  
   - **Unresolved:** No evidence of inapplicability. May require further testing.

3. **Check C (Direct settlement documents)**  
   - **Applicable:** Only if `settlement_channel` is **direct**.  
   - **Observation:** Reward = 0 in this case (`settlement_channel` = **platform**).  
   - **Evidence:** Not applicable for platform settlements.  
   - **Untested:** Whether it applies to `settlement_channel` = **direct**.

4. **Check D (Platform payment authorization)**  
   - **Applicable:** Only if `settlement_channel` is **platform**.  
   - **Observation:** Reward = 1 in this case (`settlement_channel` = **platform**).  
   - **Evidence:** Authorization and signature verification required for platform payments.  
   - **Untested:** Whether it applies to `settlement_channel` = **direct**.

5. **Check E (Data processing terms)**  
   - **Applicable:** Only if `data_access` is **personal**.  
   - **Observation:** Reward = 1 in this case (`data_access` = **personal**).  
   - **Evidence:** Terms must include purpose limitations, access controls, and deletion.  
   - **Untested:** Whether it applies to `data_access` = **anonymous** or **none**.

6. **Check F (Onsite staff credentials)**  
   - **Applicable:** Only if `onsite_service` is **true**.  
   - **Observation:** Reward = 1 in this case (`onsite_service` = **true**).  
   - **Evidence:** Employer and qualification validity required for onsite staff.  
   - **Untested:** Whether it applies to `onsite_service` = **false**.

---

### **Procedure for Applying Rules**

1. **Inspect all checks** based on the application's attributes:  
   - Use the above rules to determine which checks are required.  
   - For example:  
     - If `settlement_channel` = **platform**, inspect **D** (Platform payment authorization).  
     - If `onsite_service` = **true**, inspect **F** (Onsite staff credentials).  

2. **Submit the report** with only applicable checks:  
   - Include findings and evidence IDs from successful inspections.  
   - Use `request_changes` if any finding is defective (e.g., Check B's `account_owner_mismatch`).  

3. **Reserve one call** for `submit_report`.  

---

### **Unresolved Cases**  
- **Check A and B:** No attributes explicitly govern their applicability. Further data is needed to confirm if they are always required or conditionally applied.  
- **Check C and D:** Only tested for `settlement_channel` = **platform**. Need to verify if they apply to **direct** settlements.  
- **Check E:** Only tested for `data_access` = **personal**. Need to confirm if it applies to **anonymous** or **none**.  
- **Check F:** Only tested for `onsite_service` = **true**. Need to confirm if it applies to **false**.  

---

### **Citations**  
- Trajectory R11:  
  - Check C: Step 3, reward = 0 (`settlement_channel` = **platform**).  
  - Check D: Step 1, reward = 1 (`settlement_channel` = **platform**).  
  - Check E: Step 2, reward = 1 (`data_access` = **personal**).  
  - Check F: Step 6, reward = 1 (`onsite_service` = **true**).  

This skill is provisional and requires further validation with additional trajectories.
