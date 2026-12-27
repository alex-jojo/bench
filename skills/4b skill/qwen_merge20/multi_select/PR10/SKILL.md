

```markdown
# Supplier Application Review Skill: PR10

## Application Procedure
1. **Inspect all applicable checks** based on the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. **Submit findings** for all applicable checks, including defective ones.  
3. **Use `approve`** if all applicable checks are consistent; **use `request_changes`** if any check is defective.  
4. **Reserve one call** to complete remaining checks even after defects are found.  

---

## Applicability Rules for Each Check

### **Check A (Entity Identity)**  
- **Always required**.  
- **Condition**: Independent of attributes.  
- **Evidence**: Always applied in trajectories (e.g., R01, R02, R03).  
- **Finding**: Consistent (e.g., "subject_identity_mismatch" in R03).  

### **Check B (Account Ownership)**  
- **Always required**.  
- **Condition**: Independent of attributes.  
- **Evidence**: Always applied in trajectories (e.g., R01, R02, R03).  
- **Finding**: Consistent or mismatch (e.g., "account_owner_mismatch" in R03).  

### **Check C (Direct Settlement Documents)**  
- **Applicable when**: `settlement_channel = "direct"` and `settlement_region = "overseas"`.  
- **Evidence**: Applied in R06 (reward 1) and R08 (reward 1).  
- **Unresolved**: No evidence for `settlement_channel = "platform"` or `settlement_region = "domestic"`.  

### **Check D (Platform Payment Authorization)**  
- **Applicable when**: `settlement_channel = "platform"`.  
- **Evidence**: Applied in R02 (reward 0 for direct), R06 (reward 0 for direct), R14 (reward 1 for platform).  
- **Unresolved**: No evidence for `settlement_channel = "direct"` or other regions.  

### **Check E (Data Processing Terms)**  
- **Applicable when**: `data_access = "personal"` and all three terms (purpose limitation, access control, deletion) are present.  
- **Evidence**: Applied in R02 (reward 1), R03 (reward 1), R05 (reward 0).  
- **Unresolved**: Not applicable if `data_access = "anonymous"` or "none" (e.g., R05, R14).  

### **Check F (Onsite Staff Credentials)**  
- **Applicable when**: `onsite_service = "true"` and `data_access = "personal"`.  
- **Evidence**: Applied in R03 (reward 1), R06 (reward 1), R14 (reward 1).  
- **Unresolved**: Not applicable if `onsite_service = "false"` (e.g., R06, R14).  

---

## Conditional Rules
- **Check A and B**: Always required, independent of attributes.  
- **Check C**: Requires `settlement_channel = "direct"` and `settlement_region = "overseas"`.  
- **Check D**: Requires `settlement_channel = "platform"`.  
- **Check E**: Requires `data_access = "personal"` and presence of all three terms.  
- **Check F**: Requires `onsite_service = "true"` and `data_access = "personal"`.  

---

## Unresolved Cases
- **Check C**: May apply if `settlement_channel = "platform"` or `settlement_region = "domestic"`, but no evidence in this trajectory.  
- **Check D**: May apply if `settlement_channel = "direct"` or `settlement_region = "domestic"`, but no evidence in this trajectory.  
- **Check E**: May apply if `data_access = "anonymous"` or "none", but no evidence in this trajectory.  
- **Check F**: May apply if `onsite_service = "false"` or `data_access = "none"`, but no evidence in this trajectory.  

---

## Final Report Structure
- **Checks to include**:  
  - **Always required**: A, B.  
  - **Conditional**: C, D, E, F based on attributes.  
- **Findings**: Use `consistent` or `defective` from inspections.  
- **Evidence IDs**: Include from the trajectory (e.g., V1, V2, V3).  
- **Decision**:  
  - `approve` if all checks are consistent.  
  - `request_changes` if any check is defective.  

---

## Notes
- **Conflict Resolution**:  
  - Check E is **not applicable** when `data_access = "anonymous"` (e.g., R05, R14).  
  - Check F is **not applicable** when `onsite_service = "false"` (e.g., R06, R14).  
- **Policy**: Fixed across all applications.  
- **Uninspected Checks**: C, D, E, F may apply in other scenarios but are untested here.  

**Cited Evidence**:  
- R01: Check A (reward 1), B (reward 1).  
- R02: Check A (reward 1), B (reward 1), E (reward 1).  
- R03: Check A (reward 1), B (reward 1), E (reward 1), F (reward 1).  
- R06: Check A (reward 1), C (reward 1), F (reward 1).  
- R14: Check A (reward 1), B (reward 1), D (reward 1), F (reward 1).  
```