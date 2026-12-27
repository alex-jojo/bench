

```markdown
# Supplier Review Check Applicability Skill

## Application Procedure
1. **Inspect all applicable checks** based on the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.
2. **Apply checks** if their conditions are met (e.g., `settlement_channel` is "direct" for Check C).
3. **Submit a report** with findings and evidence IDs for all applicable checks, using `submit_report`.
4. **Use `request_changes`** if any check is defective (e.g., Check F’s "onsite_qualification_invalid").
5. **Complete all applicable checks** even if defects are found. Reserve one call to finish.

---

## Conditional Rules for Each Check

### **Check A (Entity Identity)**
- **Applicable when**: Always required.  
- **Evidence**: Applied in multiple trajectories (R02, R05, R10), with consistent findings.  
- **Unresolved**: No attribute directly links to this check, but policy allows checks to depend on up to two attributes.  

### **Check B (Account Ownership)**
- **Applicable when**: Always required.  
- **Evidence**: Applied in multiple trajectories (R02, R05, R10), with consistent findings.  
- **Unresolved**: No attribute directly links to this check, but policy allows checks to depend on up to two attributes.  

### **Check C (Direct Settlement Documents)**
- **Applicable when**: `settlement_channel` is "direct".  
- **Evidence**: Applied in R03, R06, R10 (reward 1).  
- **Ruled Out**: Not applicable when `settlement_channel` is "platform" (R02, R03, R10).  

### **Check D (Platform Payment Authorization)**
- **Applicable when**: `settlement_channel` is "platform".  
- **Evidence**: Applied in R02, R03, R10 (reward 1).  
- **Ruled Out**: Not applicable when `settlement_channel` is "direct" (R02, R03, R10).  
- **Conflict**: Some sources (R02) say it’s never required, while others (R03) say it’s required when `settlement_channel` is "platform". **Unresolved**.  

### **Check E (Data Processing Terms)**
- **Applicable when**: `data_access` is not "none" (i.e., "anonymous" or "personal").  
- **Evidence**: Applied in R02, R03, R10 (reward 1).  
- **Ruled Out**: Not applicable when `data_access` is "none" (R02, R03, R10).  

### **Check F (Onsite Staff Credentials)**
- **Applicable when**: `onsite_service` is "true".  
- **Evidence**: Applied in R02, R03, R10 (reward 1).  
- **Ruled Out**: Not applicable when `onsite_service` is "false" (R02, R03, R10).  
- **Conflict**: Some sources (R03) say it’s required when `onsite_service` is "true", while others (R10) say it’s untested. **Unresolved**.  

---

## Unresolved Cases
1. **Check D**: Conflicting evidence between R02 (never required) and R03 (required when `settlement_channel` is "platform").  
2. **Check F**: Conflicting evidence between R03 (required when `onsite_service` is "true") and R10 (untested).  
3. **Check A/B**: No attribute directly links to these checks, but policy allows checks to depend on up to two attributes.  
4. **Check C/F**: Applicability may depend on untested attributes (e.g., `settlement_region`, `supplier_tier`).  

---

## Final Report Structure
- **Include**: Checks A, B, C, E, F (as applicable).  
- **Findings**: Use `finding` and `evidence_id` from the first valid inspection.  
- **Decision**:  
  - **Approve** if all applicable checks are consistent.  
  - **Request Changes** if any check is defective (e.g., Check F’s "onsite_qualification_invalid").  

**Example Report (for R10):**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "subject_identity_mismatch", "evidence_id": "V4"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "request_changes"
}
```
```