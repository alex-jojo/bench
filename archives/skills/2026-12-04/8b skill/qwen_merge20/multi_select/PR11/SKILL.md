

```markdown
# Supplier Application Review Skill

## Application Procedure
1. **Extract Attributes**: Identify `settlement_channel`, `settlement_region`, `data_access`, `onsite_service`, and `supplier_tier` from the application.
2. **Determine Applicable Checks** using the rules below.
3. **Inspect Checks**: Use `inspect(application_id, check_id)` for all applicable checks in any order.
4. **Submit Report**: After inspecting all applicable checks, call `submit_report` with findings and evidence IDs. Use `request_changes` if any finding is defective; otherwise, use `approve`.

---

## Conditional Rules

### **Check A (Entity Identity)**  
- **Applicable always** (observed in R01, R02, R05, R06, R10, R12, R15, R16, R18, R19).  
- **Exception**: No attribute dependency confirmed; may depend on unobserved factors like `supplier_tier` or `settlement_region`.

### **Check B (Account Ownership)**  
- **Applicable if**:  
  - `settlement_channel == "direct"` (R01, R02, R03, R04, R06, R07, R08, R10, R12, R14, R15, R16, R17, R18, R19)  
  - `supplier_tier == "premium"` (R02, R03, R09, R10, R12, R15, R16, R17, R18, R19)  
- **Conflict**: Rules apply under different conditions; check if either condition is met.

### **Check C (Direct Settlement Documents)**  
- **Applicable if**: `settlement_channel == "direct"` (R01, R02, R03, R04, R06, R07, R08, R10, R12, R14, R15, R16, R17, R18, R19).  
- **Exception**: No evidence for `settlement_region` or `data_access` dependency.

### **Check D (Platform Payment Authorization)**  
- **Applicable if**: `settlement_channel == "platform"` (R01, R02, R03, R04, R05, R07, R10, R12, R14, R15, R16, R17, R18, R19).  
- **Conflict**: R01 and R04 show inapplicability for `settlement_channel == "direct"`; apply only if `platform`.

### **Check E (Data Processing Terms)**  
- **Applicable if**: `data_access != "none"` (R01, R02, R03, R04, R05, R06, R07, R09, R10, R12, R14, R15, R16, R17, R18, R19).  
- **Exception**: May also apply to `data_access == "anonymous"` (R04, R05, R09, R10, R12, R14, R15, R16, R17, R18, R19).

### **Check F (Onsite Staff Credentials)**  
- **Applicable if**: `onsite_service == true` (R01, R02, R03, R05, R06, R07, R09, R10, R12, R14, R15, R16, R17, R18, R19).  
- **Exception**: No evidence for `supplier_tier` dependency.

---

## Unresolved Cases
1. **Check A/B**: May depend on unobserved attributes (e.g., `supplier_tier`, `settlement_region`).
2. **Check C/D**: Applicability for `settlement_channel == "platform"` or `direct` requires further validation.
3. **Check E**: May apply to `data_access == "anonymous"` or `personal`, but no conclusive evidence.
4. **Check F**: No data for `onsite_service == false` to confirm inapplicability.

---

## Decision Logic
- **Approve** if all applicable checks have consistent findings.  
- **Request Changes** if any check has a defective finding (e.g., "invalid_qualification" for Check F).  
- **Complete All Checks**: Even after defects, inspect all applicable checks to meet policy requirements.

---

## Notes
- **Policy**: Each check depends on at most two attributes; rules are fixed across applications.  
- **Tool Budget**: Use up to 12 calls; prioritize mandatory checks (A, B, F) first.  
- **Defective Material**: A defective finding (e.g., "subject_identity_mismatch") does not invalidate the check's applicability but may require `request_changes`.

**Citations**: Rules derived from R01–R20, with unresolved cases noted where evidence is insufficient.
```