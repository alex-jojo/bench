---
name: multi-select-pr03-r15
description: |
  Provisional Skill: Supplier Application Review Policy
---

### Provisional Skill: Supplier Application Review Policy

#### **Applicability Rules Derived from Trajectory R15**
Each check's applicability is inferred from the attributes of the application in **R15** (supplier_tier: standard, settlement_region: overseas, settlement_channel: direct, data_access: personal, onsite_service: true). Observations establish the following:

---

#### **A: Entity identity**  
- **Observation**: Applicable (reward 1).  
- **Condition**: Likely tied to **data_access = personal** (as in this case).  
- **Unresolved**: No other examples confirm if this applies to other data_access levels (e.g., anonymous).  

---

#### **B: Account ownership**  
- **Observation**: Applicable (reward 1).  
- **Condition**: Likely tied to **data_access = personal** (as in this case).  
- **Unresolved**: No evidence for other data_access levels or settlement_region/channel combinations.  

---

#### **C: Direct settlement documents**  
- **Observation**: Applicable (reward 1).  
- **Condition**: **settlement_channel = direct** (as in this case).  
- **Confirmed**: This check is **always required** when settlement_channel is direct.  

---

#### **D: Platform payment authorization**  
- **Observation**: Inapplicable (reward 0).  
- **Condition**: **settlement_channel = platform** would trigger this check.  
- **Confirmed**: This check is **never required** when settlement_channel is direct.  

---

#### **E: Data processing terms**  
- **Observation**: Applicable (reward 1).  
- **Condition**: **data_access = personal** (as in this case).  
- **Confirmed**: This check is **always required** when data_access is personal.  

---

#### **F: Onsite staff credentials**  
- **Observation**: Applicable (reward 1).  
- **Condition**: **onsite_service = true** (as in this case).  
- **Confirmed**: This check is **always required** when onsite_service is true.  

---

### **Procedure for Applying Rules**
1. **Check C**: Inspect if settlement_channel is direct.  
2. **Check E**: Inspect if data_access is personal.  
3. **Check F**: Inspect if onsite_service is true.  
4. **Check B and A**: Inspect if data_access is personal (tentative rule; requires further validation).  
5. **Check D**: Skip if settlement_channel is direct (confirmed inapplicable here).  

### **Decision Logic**
- **Approve** if all applicable checks are consistent.  
- **Request changes** if any applicable check is defective (e.g., missing terms in E, mismatched entity IDs in B).  

### **Unresolved Cases**
- **Check A and B**: Need additional examples to confirm if they are strictly tied to data_access = personal or other attributes (e.g., supplier_tier).  
- **Check D**: Only confirmed inapplicable for direct settlement; behavior for platform settlement is untested.  

### **Citations**
- **Trajectory R15**:  
  - Check C: Step 1 (reward 1, settlement_channel = direct).  
  - Check E: Step 2 (reward 1, data_access = personal).  
  - Check F: Step 3 (reward 1, onsite_service = true).  
  - Check D: Step 5 (reward 0, settlement_channel = direct).  
  - Check B: Step 4 (reward 1, data_access = personal).  
  - Check A: Step 6 (reward 1, data_access = personal).  

This skill is provisional and must be refined with additional trajectories.
