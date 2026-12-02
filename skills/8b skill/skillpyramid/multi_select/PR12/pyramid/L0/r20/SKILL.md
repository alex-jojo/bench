---
name: multi-select-pr12-r20
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules  

#### **Applicability Rules for Checks**  
1. **Check A (Entity identity)**  
   - **Applicable always** (reward 1 in all observed cases).  
   - **Rule**: Always required.  

2. **Check B (Account ownership)**  
   - **Applicable always** (reward 1 in all observed cases).  
   - **Rule**: Always required.  

3. **Check C (Direct settlement documents)**  
   - **Applicable if** `settlement_channel == "direct"`.  
   - **Evidence**: In trajectory R20, reward 0 for `settlement_channel == "platform"`.  
   - **Rule**: Required when settlement is direct.  

4. **Check D (Platform payment authorization)**  
   - **Applicable if** `settlement_channel == "platform"`.  
   - **Evidence**: In trajectory R20, reward 1 for `settlement_channel == "platform"`.  
   - **Rule**: Required when settlement is via platform.  

5. **Check E (Data processing terms)**  
   - **Applicable if** `data_access != "none"` (i.e., "anonymous" or "personal").  
   - **Evidence**: In trajectory R20, reward 1 for `data_access == "anonymous"`.  
   - **Rule**: Required when data access is not "none".  

6. **Check F (Onsite staff credentials)**  
   - **Applicable if** `onsite_service == true`.  
   - **Evidence**: In trajectory R20, reward 0 for `onsite_service == false`.  
   - **Rule**: Required when onsite service is true.  

---

#### **Key Observations**  
- **Untested Possibilities**:  
  - The rules above are derived from a single trajectory (R20). Other combinations of attributes (e.g., `settlement_region` or `supplier_tier`) may affect applicability, but no evidence is provided.  
  - For example, `settlement_region` (domestic/overseas) or `supplier_tier` (standard/premium) may influence checks, but no observations confirm or refute this.  

- **Evidence Rules Out**:  
  - **Check C** is not required for `settlement_channel == "platform"` (observed in R20).  
  - **Check F** is not required for `onsite_service == false` (observed in R20).  

---

#### **Procedure for Application**  
1. **Inspect Checks Based on Attributes**:  
   - Use `settlement_channel`, `data_access`, and `onsite_service` to determine applicable checks.  
   - Always inspect **A** and **B**.  

2. **Submit Report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `approve` if all findings are "consistent"; otherwise, use `request_changes`.  

3. **Budget Management**:  
   - Reserve one call for `submit_report`.  

---

#### **Unresolved Cases**  
- **Check C, D, E, F**: Rules depend on `settlement_channel`, `data_access`, and `onsite_service`. No evidence links these checks to `settlement_region` or `supplier_tier`.  
- **Check A and B**: No attribute dependencies observed; rules may vary in other contexts.  

**Cite**: Trajectory R20, steps 1–7.
