---
name: multi-select-pr09-r08
description: |
  Skill: Supplier Application Check Applicability Rules
---

### Skill: Supplier Application Check Applicability Rules  
**Based on trajectory R08 (T18), the following rules govern check applicability for the given attributes.**  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Observations**: Inspected and found consistent (reward 1). No attributes directly influence this check, but it was applied regardless of public attributes.  
- **Unresolved**: No evidence rules out this check.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Required when **supplier_tier is premium**.  
- **Observations**: Applied (reward 1) for supplier_tier **premium**.  
- **Unresolved**: No evidence rules out this check.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when **settlement_region is domestic**.  
- **Observations**: Applied (reward 1) for **domestic** region, but material was invalid (finding: `direct_settlement_material_invalid`).  
- **Unresolved**: No evidence rules out this check.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Required when **settlement_channel is platform**.  
- **Observations**: Applied (reward 1) for **platform** channel.  
- **Unresolved**: No evidence rules out this check.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when **data_access is anonymous**.  
- **Observations**: Not inspected in this trajectory.  
- **Unresolved**: No evidence confirms or denies applicability.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when **onsite_service is true**.  
- **Observations**: Applied (reward 1) for **true** onsite_service.  
- **Unresolved**: No evidence rules out this check.  

---

### **Key Distinguishing Rules**  
- **Tested Possibility**: Check C is required when **settlement_region is domestic** (confirmed via trajectory).  
- **Untested Possibility**: Check E’s applicability is unresolved due to no inspection in this case.  

### **Procedure for New Applications**  
1. **Check A**: Always include.  
2. **Check B**: Include if **supplier_tier is premium**.  
3. **Check C**: Include if **settlement_region is domestic**.  
4. **Check D**: Include if **settlement_channel is platform**.  
5. **Check E**: Include if **data_access is anonymous** (requires further evidence).  
6. **Check F**: Include if **onsite_service is true**.  

**Final Report Decision**:  
- If **any check material is invalid** (e.g., Check C), submit `request_changes`.  
- Otherwise, approve.  

**Note**: Check E’s applicability remains unresolved without additional data.
