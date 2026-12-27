

```markdown
# Supplier Application Review Skill

## Application Procedure
1. **Inspect all applicable checks** based on the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.
2. **Include only applicable checks** in the report, using findings and evidence IDs from successful inspections.
3. **Submit findings** with `request_changes` if any check is defective (e.g., inconsistent or invalid findings), otherwise use `approve`.
4. **Complete all applicable checks** even after finding defects. Reserve one call for the final submission.

---

## Conditional Rules

### **Check A: Entity Identity**
- **Always required**.
- **Evidence**: Supplier name matches credential name (e.g., `S1` vs. `S1`).
- **Rule**: Always apply, regardless of attributes.

### **Check B: Account Ownership**
- **Always required**.
- **Evidence**: Account owner entity ID matches applicant's (e.g., `U1` vs. `U1`).
- **Rule**: Always apply, regardless of attributes.

### **Check C: Direct Settlement Documents**
- **Required if** `settlement_channel = "direct"`.
- **Evidence**: Document validity confirmed (e.g., `valid_on_application_date = true`).
- **Rule**: Apply only when `settlement_channel` is "direct".

### **Check D: Platform Payment Authorization**
- **Required if** `settlement_channel = "platform"`.
- **Evidence**: Platform payment authorization verified (e.g., `signature_verification = true`).
- **Rule**: Apply only when `settlement_channel` is "platform".

### **Check E: Data Processing Terms**
- **Required if** `data_access = "personal"` or `data_access = "anonymous"`.
- **Evidence**: Terms present (e.g., `purpose_limitation`, `access_control`, `deletion`).
- **Rule**: Apply if `data_access` is "personal" or "anonymous".

### **Check F: Onsite Staff Credentials**
- **Required if** `onsite_service = "true"`.
- **Evidence**: Staff credential validity confirmed (e.g., `qualification_valid = true`).
- **Rule**: Apply only when `onsite_service` is "true".

---

## Resolved Cases
- **Check A and B**: Always required, no attribute dependency.
- **Check C**: Apply when `settlement_channel = "direct"`.
- **Check D**: Apply when `settlement_channel = "platform"`.
- **Check E**: Apply when `data_access = "personal"` or `"anonymous"`.
- **Check F**: Apply when `onsite_service = "true"`.

---

## Unresolved Cases
- **Check D**: No evidence confirms applicability when `settlement_channel = "direct"` (untested in some trajectories).
- **Check F**: No evidence confirms applicability when `onsite_service = "false"` (untested in some trajectories).
- **Check A and B**: No explicit attribute dependency in some trajectories, but always required based on policy.

---

## Example Report
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V6"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "D", "finding": "inconsistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "F", "finding": "invalid", "evidence_id": "V2"}
  ],
  "decision": "request_changes"
}
```

---

## Notes
- **Check C and D**: Conflicting conditions (direct vs. platform) are resolved by checking `settlement_channel`.
- **Check E**: Conflicting evidence (personal vs. anonymous) is resolved by checking `data_access`.
- **Check F**: Conflicting evidence (true vs. false) is resolved by checking `onsite_service`.

This skill synthesizes all sources, prioritizing consistent rules and resolving conflicts based on attribute dependencies. Unresolved cases are noted for further evidence.