

# Supplier Application Review Skill

## Application Procedure
1. **Extract Attributes**: Identify `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.
2. **Inspect Applicable Checks**: Perform inspections in any order, using the following rules to determine applicability.
3. **Submit Report**: After inspecting all applicable checks, submit findings with evidence IDs. Use `approve` if all findings are consistent; otherwise, use `request_changes`.

## Conditional Rules

### **Check A (Entity Identity)**  
- **Applicable Always**: Required regardless of attributes.  
- **Evidence**: Observed in multiple trajectories (R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20).  
- **Unresolved**: Some sources suggest dependency on `supplier_tier` or `data_access`, but no consistent evidence rules this out.

### **Check B (Account Ownership)**  
- **Applicable Always**: Required regardless of attributes.  
- **Evidence**: Observed in multiple trajectories (R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20).  
- **Unresolved**: Some sources suggest dependency on `supplier_tier` or `data_access`, but no consistent evidence rules this out.

### **Check C (Direct Settlement Documents)**  
- **Applicable if** `settlement_channel == "direct"`.  
- **Evidence**: Observed in R01, R02, R03, R05, R08, R10, R11, R12, R14, R16, R19.  
- **Ruled Out**: Not applicable for `settlement_channel == "platform"`.

### **Check D (Platform Payment Authorization)**  
- **Applicable if** `settlement_channel == "platform"`.  
- **Evidence**: Observed in R01, R02, R05, R08, R10, R12, R14, R19.  
- **Ruled Out**: Not applicable for `settlement_channel == "direct"`.

### **Check E (Data Processing Terms)**  
- **Applicable if** `data_access != "none"` (i.e., "anonymous" or "personal").  
- **Evidence**: Observed in R01, R02, R03, R05, R08, R10, R12, R14, R15, R19.  
- **Ruled Out**: Not applicable for `data_access == "none"`.

### **Check F (Onsite Staff Credentials)**  
- **Applicable if** `onsite_service == true`.  
- **Evidence**: Observed in R01, R02, R03, R05, R08, R10, R12, R14, R15, R19.  
- **Ruled Out**: Not applicable for `onsite_service == false`.

## Unresolved Cases
- **Check A and B**: While majority of sources suggest they are always required, some indicate dependency on `supplier_tier` or `data_access`. Further testing is needed to confirm.
- **Check C, D, E, F**: Rules are confirmed for observed conditions, but untested for alternative attribute combinations (e.g., `settlement_region` for Check D).

## Decision Logic
- **Approve** if all applicable checks pass (no defective findings).  
- **Request Changes** if any applicable check has a defective finding (e.g., "subject_identity_mismatch" in Check A).  
- **Complete Remaining Checks**: Continue inspecting other applicable checks even after finding a defect.

## Citations
- **Trajectory R01–R20**: Observed applicability rules for all checks.  
- **Policy**: Checks depend on at most two of the five public attributes, independent of IDs or material quality.

## Notes
- A single example cannot establish universal rules. Further data is required to confirm or refute alternative conditions.  
- This skill is provisional and may require updates based on additional trajectories.