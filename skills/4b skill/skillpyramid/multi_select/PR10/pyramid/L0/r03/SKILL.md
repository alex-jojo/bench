---
name: multi-select-pr10-r03
description: |
  Skill: Supplier Application Review Rules
---

### Skill: Supplier Application Review Rules

#### **Check A: Entity Identity**  
**Applicability**: Requires **data_access** = "personal" and **supplier_tier** = "premium".  
**Observations**:  
- In the trajectory (R03, step 2), data_access was "personal" and supplier_tier was "premium", so Check A was applied.  
- The finding was a **subject_identity_mismatch** (applicant name "S1" vs. credential name "S2").  
**Unresolved**: No evidence for "never required" in this case.  

---

#### **Check B: Account Ownership**  
**Applicability**: Requires **supplier_tier** = "premium" and **onsite_service** = true.  
**Observations**:  
- In the trajectory, supplier_tier was "premium" and onsite_service was true, so Check B was applied.  
- The finding was **consistent** (applicant_entity_id = account_owner_entity_id).  
**Unresolved**: No evidence for "never required" in this case.  

---

#### **Check C: Direct Settlement Documents**  
**Applicability**: Requires **settlement_channel** = "direct" and **settlement_region** = "overseas".  
**Observations**:  
- In the trajectory, settlement_channel was "direct" and settlement_region was "overseas", so Check C was **not applied** (not inspected in the trajectory).  
- No evidence for applicability here.  

---

#### **Check D: Platform Payment Authorization**  
**Applicability**: Requires **settlement_channel** = "platform".  
**Observations**:  
- In the trajectory, settlement_channel was "direct", so Check D was **not applied**.  
- **Untested possibility**: If settlement_channel were "platform", Check D would be required.  

---

#### **Check E: Data Processing Terms**  
**Applicability**: Requires **data_access** = "personal".  
**Observations**:  
- In the trajectory, data_access was "personal", so Check E was applied.  
- The finding was **consistent** (terms_present included purpose_limitation, access_control, deletion).  
**Unresolved**: No evidence for "never required" in this case.  

---

#### **Check F: Onsite Staff Credentials**  
**Applicability**: Requires **onsite_service** = true and **data_access** = "personal".  
**Observations**:  
- In the trajectory, onsite_service was true and data_access was "personal", so Check F was applied.  
- The finding was **consistent** (employer_entity_id matched, qualification_valid = true).  
**Unresolved**: No evidence for "never required" in this case.  

---

### **Policy Notes**  
- **Always Required**: Checks E and F are always required if **data_access** = "personal".  
- **Conditional**: Checks A, B, and C depend on specific attribute combinations.  
- **Untested**: Check D is untested in this trajectory but would apply if **settlement_channel** = "platform".  
- **Preserved Alternatives**: No evidence to rule out other combinations for checks A, B, or C.  

### **Procedure**  
1. For each check, apply based on the two public attributes (as per the rules above).  
2. Submit findings for all applicable checks, including defective ones (e.g., Check A).  
3. Use **request_changes** if any finding is defective (e.g., Check A).  
4. Final decision: **approve** if all checks are consistent; **request_changes** if any mismatch.  

### **Citations**  
- **Trajectory R03, step 2**: Check A applied with data_access = "personal", supplier_tier = "premium".  
- **Trajectory R03, step 3**: Check E applied with data_access = "personal".  
- **Trajectory R03, step 4**: Check F applied with onsite_service = true, data_access = "personal".  
- **Trajectory R03, step 1**: Check B applied with supplier_tier = "premium", onsite_service = true.  

This skill is derived from the observed trajectory and adheres to the fixed review policy. Unresolved cases (e.g., Check C) require further evidence.
