---
name: multi-select-pr04-r19
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicable Checks and Conditions**
1. **Check A (Entity Identity)**  
   - **Rule**: Always required (independent of attributes).  
   - **Observation**: Applied in the trajectory (rewarded 1), found consistent.  
   - **Evidence**: No attributes directly influence this check.  

2. **Check B (Account Ownership)**  
   - **Rule**: Required when `supplier_tier` is **premium**.  
   - **Observation**: Applied in the trajectory (rewarded 1), found a mismatch.  
   - **Evidence**: Supplier tier is **premium**, triggering the check.  

3. **Check E (Data Processing Terms)**  
   - **Rule**: Required when `data_access` is **personal**.  
   - **Observation**: Applied in the trajectory (rewarded 1), found consistent.  
   - **Evidence**: `data_access` is **personal**, fulfilling the condition.  

4. **Check C (Direct Settlement Documents)**  
   - **Rule**: Not tested in this trajectory.  
   - **Unresolved**: May depend on `settlement_region` (**domestic**) and `settlement_channel` (**direct**).  
   - **Evidence**: No inspection performed; applicability unknown.  

5. **Check D (Platform Payment Authorization)**  
   - **Rule**: Not tested in this trajectory.  
   - **Unresolved**: May depend on `settlement_channel` (**direct**), which may exclude this check.  
   - **Evidence**: No inspection performed; applicability unknown.  

6. **Check F (Onsite Staff Credentials)**  
   - **Rule**: Ruled out due to `onsite_service` being **false**.  
   - **Observation**: Not applied in the trajectory.  
   - **Evidence**: `onsite_service` is **false**, so this check is not required.  

---

### **Untested Possibilities vs. Ruled-Out Cases**
- **Untested**: Checks **C**, **D** (dependent on `settlement_channel` or `settlement_region` but not confirmed in this trajectory).  
- **Ruled-Out**: Check **F** (due to `onsite_service` being false).  

---

### **Procedure for Applying Rules**
1. **Check A**: Always apply.  
2. **Check B**: Apply if `supplier_tier` is **premium**.  
3. **Check E**: Apply if `data_access` is **personal**.  
4. **Check C/D**: Inspect if `settlement_region` and `settlement_channel` match the criteria (e.g., `domestic` and `direct` for C).  
5. **Check F**: Skip if `onsite_service` is **false**.  

---

### **Report Submission Example**
For an application with:  
- `settlement_region`: domestic  
- `settlement_channel`: direct  
- `data_access`: personal  
- `onsite_service`: false  
- `supplier_tier`: premium  

**Applicable Checks**: A, B, E.  
**Findings**:  
- A: consistent (evidence: V1)  
- B: account_owner_mismatch (evidence: V3)  
- E: consistent (evidence: V2)  
**Decision**: `request_changes` (due to B's mismatch).  

---

### **Unresolved Cases**
- Check C's applicability depends on `settlement_region` and `settlement_channel` but was not tested in this trajectory.  
- Check D's applicability is ambiguous without further evidence.  

This skill is derived from the trajectory **R19** (step 4, submission).
