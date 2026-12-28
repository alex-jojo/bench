---
name: multi-select-pr03-r18
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules for Each Check**
1. **Check A (Entity Identity)**  
   - **Always required** (not dependent on public attributes).  
   - **Observation**: Inspected in trajectory R18, found consistent. Reward was 1 for the first valid inspection.  
   - **Unresolved**: No public attributes influence this check.  

2. **Check B (Account Ownership)**  
   - **Required if `supplier_tier` is "premium"**.  
   - **Observation**: Inspected in R18, found consistent. Reward was 1 for the first valid inspection.  
   - **Evidence**: Supplier tier is "premium" in this case.  

3. **Check C (Direct Settlement Documents)**  
   - **Required if `settlement_channel` is "direct"**.  
   - **Observation**: Inspected in R18, found consistent. Reward was 1 for the first valid inspection.  
   - **Evidence**: `settlement_channel` is "direct".  

4. **Check D (Platform Payment Authorization)**  
   - **Required if `settlement_channel` is "platform"**.  
   - **Observation**: Inspected in R18, found consistent but reward was 0 (first inspection).  
   - **Unresolved**: Check D is **not applicable** here because `settlement_channel` is "direct", not "platform".  

5. **Check E (Data Processing Terms)**  
   - **Required if `data_access` is "anonymous"**.  
   - **Observation**: Inspected in R18, found consistent. Reward was 1 for the first valid inspection.  
   - **Evidence**: `data_access` is "anonymous".  

6. **Check F (Onsite Staff Credentials)**  
   - **Required if `onsite_service` is "true"**.  
   - **Observation**: Not inspected in R18. `onsite_service` is "false", so this check is **not applicable**.  

---

### **Report Submission Procedure**
1. **Applicable Checks**: A, B, C, E.  
2. **Findings**: All checks (A, B, C, E) were consistent. Check D was inspected but not applicable.  
3. **Decision**: `approve` (no defects found).  
4. **Evidence IDs**: Use findings from R18: `V1` (D), `V2` (B), `V3` (C), `V4` (A), `V5` (E).  

---

### **Unresolved Cases**
- **Check A**: No public attributes influence its applicability.  
- **Check D**: Not applicable in this case due to `settlement_channel` being "direct".  
- **Check F**: Not applicable due to `onsite_service` being "false".  

### **Policy Notes**
- Each check is based on **at most two public attributes** (as per the policy).  
- **Check A** is always required, but its applicability is not tied to any public attribute.  
- **Check D** is **not applicable** here due to `settlement_channel` being "direct".  

**Trajectory Reference**: R18, steps 1–6.
