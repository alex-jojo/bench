---
name: multi-select-pr06-r11
description: |
  Provisional Skill for Supplier Review Policy
---

### Provisional Skill for Supplier Review Policy

**Observations from Trajectory R11 (Application P1):**

#### **Check Applicability Rules**
1. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel == "platform"`  
   - **Evidence:** Inspected in R11 (reward=1) for application with `settlement_channel: platform`.  
   - **Unresolved:** No data on whether it applies for `settlement_channel: direct`.  

2. **Check E (Data processing terms)**  
   - **Applies when:** `data_access == "personal"`  
   - **Evidence:** Inspected in R11 (reward=1) for application with `data_access: personal`.  
   - **Unresolved:** No data on whether it applies for `data_access: anonymous` or `none`.  

3. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service == true`  
   - **Evidence:** Inspected in R11 (reward=1) for application with `onsite_service: true`.  
   - **Unresolved:** No data on whether it applies for `onsite_service: false`.  

4. **Check B (Account ownership)**  
   - **Applies unconditionally** (no public attribute dependency identified).  
   - **Evidence:** Inspected in R11 (reward=1) regardless of public attributes.  
   - **Unresolved:** No data to confirm if it depends on any attributes (e.g., `supplier_tier` or `settlement_region`).  

5. **Check A (Entity identity)**  
   - **Applies unconditionally** (no public attribute dependency identified).  
   - **Evidence:** Inspected in R11 (reward=1) regardless of public attributes.  
   - **Unresolved:** No data to confirm if it depends on any attributes (e.g., `supplier_name` or `supplier_tier`).  

6. **Check C (Direct settlement documents)**  
   - **Unresolved:** Not inspected in R11. No evidence to determine dependency on `settlement_channel` or other attributes.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes:**  
   - Use `inspect` for **Check D** if `settlement_channel == "platform"`.  
   - Use `inspect` for **Check E** if `data_access == "personal"`.  
   - Use `inspect` for **Check F** if `onsite_service == true`.  

2. **Always inspect Checks A and B** regardless of attributes.  
   - These checks may have no attribute dependency (based on R11).  

3. **Skip Check C** unless `settlement_channel == "direct"` (unconfirmed).  

4. **Submit report:**  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `decision: request_changes` if any finding is defective (e.g., `account_owner_mismatch`).  

---

#### **Unresolved Cases**
- **Check C:** No evidence to determine dependency on `settlement_channel` or other attributes.  
- **Checks A and B:** No evidence to confirm whether they depend on any attributes (e.g., `supplier_tier` or `supplier_name`).  

**Cite:** Trajectory R11 (steps 1–6) for observed conditions.
