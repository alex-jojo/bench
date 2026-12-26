

```markdown
# Supplier Review Applicability Skill

## Application Procedure

1. **Inspect all applicable checks** based on the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.
2. **Submit a report** with findings and evidence IDs for each applicable check. Use `request_changes` if any check is defective (e.g., inconsistent findings), otherwise use `approve`.
3. **Complete all applicable checks** even if a defect is found. Reserve one call to finish.

---

## Conditional Rules

### **Always Required Checks**
- **Check A (Entity Identity)**: Always required.  
  - **Evidence**: Consistent (applicant name matches credential) or defective (e.g., identity mismatch).  
  - **Rule**: Always apply regardless of attributes.

- **Check B (Account Ownership)**: Always required.  
  - **Evidence**: Consistent (entity IDs match) or defective (e.g., mismatch).  
  - **Rule**: Always apply regardless of attributes.

### **Conditional Checks**
- **Check C (Direct Settlement Documents)**: Required if `settlement_channel = "direct"`.  
  - **Evidence**: Consistent (valid document) or defective (e.g., invalid certificate).  
  - **Rule**: Apply when `settlement_channel` is "direct".

- **Check D (Platform Payment Authorization)**: Required if `settlement_channel = "platform"`.  
  - **Evidence**: Consistent (valid authorization) or defective (e.g., missing signature).  
  - **Rule**: Apply when `settlement_channel` is "platform".

- **Check E (Data Processing Terms)**: Required if `data_access ≠ "none"` (i.e., "anonymous" or "personal").  
  - **Evidence**: Consistent (terms present) or defective (e.g., missing deletion terms).  
  - **Rule**: Apply when `data_access` is "anonymous" or "personal".

- **Check F (Onsite Staff Credentials)**: Required if `onsite_service = true`.  
  - **Evidence**: Consistent (valid credentials) or defective (e.g., invalid qualification).  
  - **Rule**: Apply when `onsite_service` is "true".

---

## Unresolved Cases

- **Check C/D/E/F**: Applicability depends on untested attributes in some scenarios. For example:  
  - **Check C**: May apply if `settlement_region = "domestic"` and `settlement_channel = "direct"`.  
  - **Check D**: May apply if `settlement_region = "overseas"` and `settlement_channel = "platform"`.  
  - **Check E**: May apply if `data_access = "personal"` and `supplier_tier = "premium"`.  
  - **Check F**: May apply if `onsite_service = "true"` and `data_access = "personal"`.  

- **Check A/B**: No attribute dependency is explicitly tied to their applicability in this policy. However, they are always required based on observed trajectories.

---

## Decision Logic

- **Approve**: If all applicable checks are consistent (e.g., no defective findings).  
- **Request Changes**: If any check is defective (e.g., inconsistent findings, missing terms, invalid credentials).  
- **Continue Inspections**: Even after finding a defect, inspect all applicable checks to ensure completeness.

---

## Notes

- **Defective Material**: A defective check (e.g., invalid credential) is still considered applicable for the observed case but may require changes.  
- **Policy Constraints**: Checks depend on at most two attributes. Always apply checks based on the five public attributes.  
- **Unobserved Conditions**: If a check is not tested in a trajectory, its applicability remains unresolved and should be inspected in new cases.

---

## Example Report

```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "defective", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"}
  ],
  "decision": "request_changes"
}
```

**Decision Rationale**: Check C is defective (invalid document), so `request_changes` is required. All other checks are consistent.
```