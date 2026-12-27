

```markdown
# Supplier Application Review Skill

## Application Procedure
1. **Inspect all applicable checks** based on the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.
2. **Submit a report** with findings for all applicable checks, including evidence IDs and a decision (`approve` or `request_changes`).
3. **Complete all checks** even if defects are found. Reserve one call to finish.

---

## Conditional Rules for Applicable Checks

### **Check A (Entity Identity)**
- **Always required**.
- **Applicability**: Independent of attributes.
- **Evidence**: Consistent (reward 1) if applicant name matches credential.

### **Check B (Account Ownership)**
- **Required when** `supplier_tier` is **premium**.
- **Applicability**: Always required for **premium-tier suppliers**.
- **Evidence**: Consistent (reward 1) if entity IDs match; defective (reward 1) if mismatched.

### **Check C (Direct Settlement Documents)**
- **Required when** `settlement_channel` is **direct**.
- **Applicability**: Not required if `settlement_channel` is **platform**.
- **Evidence**: Consistent (reward 1) if documents are valid and verified.

### **Check D (Platform Payment Authorization)**
- **Required when** `settlement_channel` is **platform**.
- **Applicability**: Not required if `settlement_channel` is **direct**.
- **Evidence**: Consistent (reward 1) if authorization is verified.

### **Check E (Data Processing Terms)**
- **Required when** `data_access` is **personal** or **anonymous**.
- **Applicability**: Not required if `data_access` is **none**.
- **Evidence**: Consistent (reward 1) if terms (purpose limitation, access control, deletion) are present. Defective (reward 1) if terms are missing.

### **Check F (Onsite Staff Credentials)**
- **Required when** `onsite_service` is **true**.
- **Applicability**: Not required if `onsite_service` is **false**.
- **Evidence**: Consistent (reward 1) if credentials are valid. Defective (reward 1) if invalid.

---

## Unresolved Cases
1. **Check C and D**: 
   - **Check C** may apply if `settlement_channel` is **direct** and `settlement_region` is **domestic**, but no evidence confirms this.
   - **Check D** may apply if `settlement_channel` is **platform**, but no evidence confirms this in this trajectory.
2. **Check B**: 
   - Policy may depend on non-public attributes (entity IDs), but trajectory confirms it is always required.
3. **Check E**: 
   - Applicability may depend on `settlement_region` (e.g., **overseas**) in other cases, but not confirmed here.
4. **Check F**: 
   - Applicability may depend on `supplier_tier` in other cases, but not confirmed here.

---

## Report Submission Example
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V2"},
    {"check_id": "E", "finding": "data_terms_missing", "evidence_id": "V3"}
  ],
  "decision": "request_changes"
}
```

---

## Key Inferences
- **Always Required**: Checks A, B, E, F (based on attributes or universal rules).
- **Conditional Requirements**: Checks C, D depend on `settlement_channel`.
- **Defective Cases**: Check B (mismatch), Check E (missing terms) may require changes.

This skill synthesizes all sources, preserving attribute-based rules, unresolved cases, and the fixed policy of using at most two attributes per check.
```