---
name: multi-select-pr10-r15
description: |
  Skill: Supplier Application Check Applicability Rules
---

### Skill: Supplier Application Check Applicability Rules  
**Based on Trajectory R15 (Step 1–5)**  

#### **Check A: Entity Identity**  
- **Applicability Rule**: Required when **data_access** is *anonymous* and **supplier_tier** is *premium*.  
- **Observations**:  
  - Applied in R15 (data_access: anonymous, supplier_tier: premium).  
  - Finding: *consistent* (no defect).  
- **Unresolved**: No other trajectory data.  

#### **Check B: Account Ownership**  
- **Applicability Rule**: Required when **data_access** is *anonymous* and **supplier_tier** is *premium*.  
- **Observations**:  
  - Applied in R15 (same attributes as Check A).  
  - Finding: *consistent*.  
- **Unresolved**: No other trajectory data.  

#### **Check D: Platform Payment Authorization**  
- **Applicability Rule**: Required when **settlement_channel** is *platform*.  
- **Observations**:  
  - Applied in R15 (settlement_channel: platform).  
  - Finding: *consistent*.  
- **Unresolved**: No other trajectory data.  

#### **Check F: Onsite Staff Credentials**  
- **Applicability Rule**: Required when **onsite_service** is *true* and **data_access** is *anonymous*.  
- **Observations**:  
  - Applied in R15 (onsite_service: true, data_access: anonymous).  
  - Finding: *consistent*.  
- **Unresolved**: No other trajectory data.  

---

### **Un-tested Possibilities**  
1. **Check C: Direct Settlement Documents**  
   - **Untested**: No evidence in R15.  
   - **Possible Rule**: May depend on **settlement_region** (domestic) and **settlement_channel** (platform).  
   - **Note**: No data to confirm applicability.  

2. **Check E: Data Processing Terms**  
   - **Untested**: No evidence in R15.  
   - **Possible Rule**: May depend on **data_access** (anonymous) and **supplier_tier** (premium).  
   - **Note**: No data to confirm applicability.  

---

### **Policy Notes**  
- **Always Required**: Checks A, B, D, F are tied to specific attribute combinations in R15.  
- **Never Required**: Not explicitly ruled out; depends on other attributes (e.g., settlement_region, data_access).  
- **Alternative Explanations**:  
  - Checks A/B may also depend on **settlement_region** (domestic) or **supplier_tier** (premium).  
  - Check F could also depend on **onsite_service** (true) alone, but evidence in R15 links it to **data_access**.  

### **Procedure for Future Applications**  
1. **Inspect Checks**:  
   - **A/B**: If **data_access** is *anonymous* and **supplier_tier** is *premium*.  
   - **D**: If **settlement_channel** is *platform*.  
   - **F**: If **onsite_service** is *true* and **data_access** is *anonymous*.  
2. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use **approve** if all findings are *consistent*; use **request_changes** if any finding is *defective*.  
3. **Reserve One Call**: Complete remaining checks even if defects are found.  

**Citation**: Trajectory R15 (Steps 1–5).  
**Note**: Rules are provisional; other trajectories may alter applicability.
