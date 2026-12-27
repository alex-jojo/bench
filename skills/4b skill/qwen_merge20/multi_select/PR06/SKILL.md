

```markdown
# Supplier Application Review Skill

## Application Procedure

1. **Inspect all applicable checks** based on the five public attributes:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
   - Each check is a Boolean function of at most two attributes.  
   - Inspect checks in any order, but complete all applicable checks even if defects are found.  

2. **Submit a report** with:  
   - An array of checks (each with `check_id`, `finding`, `evidence_id`).  
   - A `decision` of `"approve"` or `"request_changes"` based on findings.  
   - Use `request_changes` if any check has a defective finding (e.g., `subject_identity_mismatch`).  

3. **Finalize the report** after inspecting all applicable checks, ensuring no duplicates or extra entries.  

---

## Conditional Rules

### **Check A (Entity Identity)**  
- **Always required**.  
- **Applicability**: No public attribute dependency.  
- **Evidence**: Always inspected (reward 1) in all trajectories.  
- **Finding**:  
  - `"consistent"` if applicant name matches credential.  
  - `"subject_identity_mismatch"` if names do not match.  

### **Check B (Account Ownership)**  
- **Always required**.  
- **Applicability**: No public attribute dependency.  
- **Evidence**: Always inspected (reward 1) in all trajectories.  
- **Finding**:  
  - `"consistent"` if entity IDs match.  
  - `"account_owner_mismatch"` if IDs do not match.  

### **Check C (Direct Settlement Documents)**  
- **Required when** `settlement_channel = "direct"`.  
- **Evidence**: Inspected (reward 1) if channel is direct.  
- **Finding**:  
  - `"consistent"` if document details are valid.  
  - `"defective"` if document is invalid.  

### **Check D (Platform Payment Authorization)**  
- **Required when** `settlement_channel = "platform"`.  
- **Evidence**: Inspected (reward 1) if channel is platform.  
- **Finding**:  
  - `"consistent"` if authorization is valid.  
  - `"defective"` if authorization is invalid.  

### **Check E (Data Processing Terms)**  
- **Required when** `data_access = "personal"` or `data_access = "anonymous"`.  
- **Evidence**: Inspected (reward 1) if data access is personal/anonymous.  
- **Finding**:  
  - `"consistent"` if terms (purpose limitation, access control, deletion) are present.  
  - `"defective"` if terms are missing.  

### **Check F (Onsite Staff Credentials)**  
- **Required when** `onsite_service = "true"`.  
- **Evidence**: Inspected (reward 1) if service is onsite.  
- **Finding**:  
  - `"consistent"` if credentials are valid.  
  - `"defective"` if credentials are invalid.  

---

## Unresolved Cases

1. **Check E**:  
   - **Unresolved**: Applicability depends on `data_access` (personal/anonymous), but no evidence confirms this in all cases.  
   - **Example**: If `data_access = "none"`, Check E is not required, but this is untested.  

2. **Check F**:  
   - **Unresolved**: Applicability depends on `onsite_service`, but in some trajectories, it is not applied even when `onsite_service = "true"` (e.g., if `supplier_tier = "premium"`).  

3. **Check D**:  
   - **Unresolved**: Applicability depends on `settlement_channel`, but in some cases, it is not applied when `settlement_channel = "direct"` (e.g., if `settlement_region = "domestic"`).  

4. **Check C**:  
   - **Unresolved**: Applicability depends on `settlement_channel`, but in some cases, it is not applied when `settlement_region = "overseas"` (e.g., if `settlement_channel = "platform"`).  

---

## Example Report

```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "defective", "evidence_id": "V3"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V6"}
  ],
  "decision": "request_changes"
}
```

---

## Notes

- **Policy**: All checks are required based on public attributes, but some are always required (A, B).  
- **Conflicts**: If a check is required in one scenario but not in another (e.g., Check D for platform vs. Check C for direct), apply based on the current attributes.  
- **Uninspected checks**: If a check is not applied, it is not included in the report.  
- **Defective findings**: Use `request_changes` if any check has a defective finding (e.g., `subject_identity_mismatch`, `account_owner_mismatch`).  

This skill synthesizes all rules from the provided trajectories, preserving distinct cases and unresolved dependencies for further analysis.
```