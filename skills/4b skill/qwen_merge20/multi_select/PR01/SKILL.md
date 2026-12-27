

```markdown
# Supplier Application Review Skill

## Application Procedure
1. **Inspect each check** based on the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.
2. **Submit findings** with `submit_report(application_id, report)` after inspecting all applicable checks.
3. **Include only applicable checks** in the report, with their findings and evidence IDs from this episode.
4. **Decide `approve`** if all applicable checks are consistent; **use `request_changes`** if any finding is defective.
5. **Complete remaining checks** even after finding a defect.

---

## Conditional Rules

### **Check A: Entity Identity**
- **Always required** regardless of attributes.  
- **Applicability**: Always apply.  
- **Evidence**: Consistent when applicant name matches credential.  

### **Check B: Account Ownership**
- **Always required** regardless of attributes.  
- **Applicability**: Always apply.  
- **Evidence**: Consistent when account owner’s entity ID matches applicant’s.  
- **Unresolved**: Conflicting evidence suggests applicability may depend on `supplier_tier` (e.g., premium), but no definitive rule exists.

### **Check C: Direct Settlement Documents**
- **Required when** `settlement_channel` is `direct`.  
- **Applicability**: Apply if `settlement_channel = "direct"`.  
- **Evidence**: Consistent when `settlement_channel = "direct"`.  

### **Check D: Platform Payment Authorization**
- **Required when** `settlement_channel` is `platform`.  
- **Applicability**: Apply if `settlement_channel = "platform"`.  
- **Evidence**: Consistent when `settlement_channel = "platform"`.  

### **Check E: Data Processing Terms**
- **Required when** `data_access` is `personal`.  
- **Applicability**: Apply if `data_access = "personal"`.  
- **Evidence**: Consistent when `data_access = "personal"`.  

### **Check F: Onsite Staff Credentials**
- **Required when** `onsite_service` is `true`.  
- **Applicability**: Apply if `onsite_service = "true"`.  
- **Evidence**: Consistent when `onsite_service = "true"`.  

---

## Unresolved Cases

- **Check B**: Conflicting evidence suggests applicability may depend on `supplier_tier` (e.g., premium), but no definitive rule exists.  
- **Check C/E/F**: Applicability is tied to specific attributes, but untested in some cases.  
- **Check D**: Applicability is tied to `settlement_channel`, but no evidence confirms it in all scenarios.

---

## Example Report Structure

```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V6"}
  ],
  "decision": "approve"
}
```

**Note**: Include only applicable checks. Use `request_changes` if any finding is defective (e.g., `account_owner_mismatch` in Check B).

---
```