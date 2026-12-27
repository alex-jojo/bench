

```markdown
# Supplier Application Review Applicability Rules

## Application Procedure
1. **Inspect all applicable checks** based on the five public attributes:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
   - Use `inspect(application_id, check_id)` for each applicable check.  
2. **Submit a report** with findings and evidence IDs for all applicable checks.  
3. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check is defective (e.g., inconsistent findings).  
4. **Complete remaining checks** even after defects are found.  

---

## Conditional Rules for Applicable Checks

### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Condition**: No public attribute dependency.  
- **Evidence**: Consistent (applicant name matches credential name).  

### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Condition**: No public attribute dependency.  
- **Evidence**: Consistent (entity IDs match).  
- **Note**: Some sources suggest it is tied to `supplier_tier` (premium), but this is unresolved.  

### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when `settlement_channel` is **direct**.  
- **Evidence**: Consistent (document valid).  

### **Check D: Platform Payment Authorization**  
- **Applicability**: Required when `settlement_channel` is **platform**.  
- **Evidence**: Consistent (signature verified).  

### **Check E: Data Processing Terms**  
- **Applicability**: Required when `data_access` is **personal**.  
- **Evidence**: Consistent (terms present: purpose limitation, access control, deletion).  

### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when `onsite_service` is **true**.  
- **Evidence**: Consistent (valid employer and qualification).  

---

## Unresolved Cases
- **Check B**: Applicability may depend on `supplier_tier` (premium) or be always required, but no evidence resolves this conflict.  
- **Check A and B**: No public attribute dependency is explicitly tied to their applicability, though they are always required in some sources.  
- **Check C, D, E, F**: Applicability is tied to specific attributes, but untested in some cases.  

---

## Example Report Structure
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V5"}
  ],
  "decision": "approve"
}
```

**Note**: Include only checks confirmed by the trajectory. Unresolved checks (e.g., Check B) are not included unless their conditions are met.  

---

## Policy Notes
- **Always Required**: Checks A and B are always required, though their applicability is not tied to public attributes.  
- **Conditional**: Checks C, D, E, and F depend on specific attributes.  
- **Unresolved**: Check B's applicability may depend on `supplier_tier` (premium), but this is not confirmed.  
- **Material Defects**: A failed submission is evidence against the observed case, not a general rule.  
```