---
name: multi-select-pr01-r12
description: |
  Skill: Supplier Application Check Applicability Rules
---

### Skill: Supplier Application Check Applicability Rules  
**Based on trajectory R12 (steps 1–6)**  

#### **Applicability Rules**  
1. **Check A (Entity identity)**  
   - **Condition**: Always required.  
   - **Evidence**: Applied in trajectory R12 (step 3) with reward 1.  
   - **Note**: No attribute dependencies observed in this case.  

2. **Check B (Account ownership)**  
   - **Condition**: Always required.  
   - **Evidence**: Applied in trajectory R12 (step 5) with reward 1.  
   - **Note**: No attribute dependencies observed in this case.  

3. **Check C (Direct settlement documents)**  
   - **Condition**: Required if **settlement_channel is "direct"**.  
   - **Evidence**: Applied in trajectory R12 (step 4) with reward 1.  
   - **Attribute Match**: `settlement_channel = "direct"` (from application P1).  

4. **Check D (Platform payment authorization)**  
   - **Condition**: **Not required** in this case.  
   - **Evidence**: Not inspected in trajectory R12.  
   - **Unresolved**: No evidence to determine applicability.  

5. **Check E (Data processing terms)**  
   - **Condition**: Required if **data_access is "personal"**.  
   - **Evidence**: Applied in trajectory R12 (step 2) with reward 1.  
   - **Attribute Match**: `data_access = "personal"` (from application P1).  

6. **Check F (Onsite staff credentials)**  
   - **Condition**: Required if **onsite_service is "true"**.  
   - **Evidence**: Applied in trajectory R12 (step 1) with reward 1.  
   - **Attribute Match**: `onsite_service = true` (from application P1).  

---

### **Unresolved Possibilities**  
- **Check D**: No evidence in trajectory R12 to determine its applicability.  
- **Check A/B**: No attribute dependencies observed in this case, but the policy allows checks to be always required.  

---

### **Procedure for Applying Rules**  
1. **Inspect all checks** (A–F) in any order.  
2. **Determine applicability** based on the five public attributes:  
   - **Check C**: If `settlement_channel = "direct"`.  
   - **Check E**: If `data_access = "personal"`.  
   - **Check F**: If `onsite_service = true`.  
   - **Checks A/B**: Always required (based on trajectory evidence).  
   - **Check D**: Unresolved; no evidence in this case.  
3. **Submit findings** with `request_changes` if any check returns a defective finding (e.g., `onsite_qualification_invalid`).  
4. **Include all applicable checks** in the report, with findings and evidence IDs from the inspection.  

---

### **Key Observations**  
- **Trajectory R12** confirms that checks A, B, C, E, and F are applicable under their respective conditions.  
- **Check D** was not inspected, and its applicability remains unresolved.  
- **Policy**: Each check depends on at most two attributes, and the organization’s rules are fixed.  

**Note**: This skill is based on the single trajectory provided. Further evidence may refine the rules.
