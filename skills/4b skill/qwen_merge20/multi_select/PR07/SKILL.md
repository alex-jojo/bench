

```markdown
# Supplier Application Review Skill

## Application Procedure

1. **Inspect all applicable checks** (A–F) based on the five public attributes:  
   - `settlement_region` (domestic/overseas)  
   - `settlement_channel` (direct/platform)  
   - `data_access` (none/anonymous/personal)  
   - `onsite_service` (true/false)  
   - `supplier_tier` (standard/premium)  

2. **Apply checks based on the following rules**:  
   - **Check A (Entity Identity)**: Always required.  
   - **Check B (Account Ownership)**: Always required.  
   - **Check C (Direct Settlement Documents)**: Required if `settlement_channel == "direct"`.  
   - **Check D (Platform Payment Authorization)**: Required if `settlement_channel == "platform"`.  
   - **Check E (Data Processing Terms)**: Required if `data_access == "personal"`.  
   - **Check F (Onsite Staff Credentials)**: Required if `onsite_service == "true"`.  

3. **Submit a report** with findings and evidence IDs for all applicable checks. Use `request_changes` if any check is defective (e.g., inconsistent findings), otherwise `approve`.  

4. **Complete all applicable checks** even if a defect is found. Reserve one call for the final submission.  

---

## Conditional Rules for Each Check

### **Check A (Entity Identity)**  
- **Applies when**: Always required.  
- **Observation**: Consistent in all tested cases (e.g., applicant name matches credential).  
- **Unresolved**: No attribute dependency identified, but the check is always required per policy.  

### **Check B (Account Ownership)**  
- **Applies when**: Always required.  
- **Observation**: Consistent in all tested cases (e.g., entity IDs match).  
- **Unresolved**: No attribute dependency identified, but the check is always required per policy.  

### **Check C (Direct Settlement Documents)**  
- **Applies when**: `settlement_channel == "direct"`.  
- **Observation**: Consistent in cases where `settlement_channel` is direct (e.g., valid document, issuer verified).  
- **Unresolved**: No evidence for other conditions (e.g., `settlement_channel == "platform"`).  

### **Check D (Platform Payment Authorization)**  
- **Applies when**: `settlement_channel == "platform"`.  
- **Observation**: Consistent in cases where `settlement_channel` is platform (e.g., authorized entity matches, signature verified).  
- **Unresolved**: No evidence for other conditions (e.g., `settlement_channel == "direct"`).  

### **Check E (Data Processing Terms)**  
- **Applies when**: `data_access == "personal"`.  
- **Observation**: Consistent in cases where `data_access` is personal (e.g., purpose limitation, access control, deletion terms present).  
- **Unresolved**: No evidence for other conditions (e.g., `data_access == "anonymous"`).  

### **Check F (Onsite Staff Credentials)**  
- **Applies when**: `onsite_service == "true"`.  
- **Observation**: Consistent in cases where `onsite_service` is true (e.g., valid employer, credential validity).  
- **Unresolved**: No evidence for other conditions (e.g., `onsite_service == "false"`).  

---

## Unresolved Cases

- **Check D and F**:  
  - **Check D**: Not tested in cases where `settlement_channel == "direct"`.  
  - **Check F**: Not tested in cases where `onsite_service == "false"`.  
  - **Policy Note**: Checks depend on at most two attributes, but unresolved cases may require further evidence.  

- **Check B**:  
  - In some trajectories, `supplier_tier` or `settlement_region` are tied to its applicability, but no consistent rule is confirmed.  

- **Check E**:  
  - In some cases, `data_access == "anonymous"` is required, but no evidence confirms this rule.  

---

## Decision Rules

- **Approve**: If all applicable checks are consistent (e.g., `check_id` with `finding: "consistent"`).  
- **Request Changes**: If any check is defective (e.g., `check_id` with `finding: "data_terms_missing"`).  
- **Final Decision**: Use `approve` or `request_changes` based on the findings of all applicable checks.  

---

## Example Report

```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V1"}
  ],
  "decision": "approve"
}
```

**Note**: Include only applicable checks with their findings and evidence IDs. Use `request_changes` if any check is defective.  

--- 

## Policy Notes

- **Always Required**: Checks A and B are always required, independent of attributes.  
- **Attribute-Dependent**: Checks C, D, E, and F depend on specific attributes.  
- **Unresolved**: Cases where checks are not tested or conflicting rules exist require further evidence.  

This skill synthesizes all observed rules and unresolved cases from the provided trajectories, adhering to the fixed review policy.  
```