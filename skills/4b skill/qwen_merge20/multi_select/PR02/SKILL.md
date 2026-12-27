

```markdown
# Supplier Review Applicability Skill

## Application Procedure
1. **Inspect all checks** (A–F) in any order using `inspect(application_id, check_id)`.
2. **Record findings and evidence IDs** from successful inspections.
3. **Submit the report** with `submit_report(application_id, report)` using only applicable checks.
4. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check is defective (e.g., inconsistent material).  
5. **Complete all applicable checks** even if defects are found.  

---

## Conditional Rules

### **Check A: Entity Identity**  
- **Always required**.  
- **Evidence**: Consistent in multiple trajectories (reward 1).  
- **Unresolved**: No attribute dependency observed in the policy.  

### **Check B: Account Ownership**  
- **Always required**.  
- **Evidence**: Consistent in multiple trajectories (reward 1).  
- **Unresolved**: No attribute dependency observed in the policy.  

### **Check C: Direct Settlement Documents**  
- **Required when**: `settlement_channel = "direct"`.  
- **Evidence**: Consistent in trajectories where `settlement_channel = "direct"` (reward 1).  
- **Ruled out**: Not required when `settlement_channel = "platform"` (reward 0).  

### **Check D: Platform Payment Authorization**  
- **Required when**: `settlement_channel = "platform"`.  
- **Evidence**: Consistent in trajectories where `settlement_channel = "platform"` (reward 1).  
- **Ruled out**: Not required when `settlement_channel = "direct"` (reward 0).  

### **Check E: Data Processing Terms**  
- **Required when**: `data_access = "personal"`.  
- **Evidence**: Consistent in trajectories where `data_access = "personal"` (reward 1).  
- **Ruled out**: Not required when `data_access = "none"` (reward 0).  

### **Check F: Onsite Staff Credentials**  
- **Required when**: `onsite_service = "true"`.  
- **Evidence**: Consistent in trajectories where `onsite_service = "true"` (reward 1).  
- **Ruled out**: Not required when `onsite_service = "false"` (reward 0).  

---

## Unresolved Cases
- **Check A**: No attribute dependency observed in the policy, but some sources suggest it depends on `data_access` or `supplier_tier`.  
- **Check B**: No attribute dependency observed in the policy, but some sources suggest it depends on `supplier_tier`.  
- **Check C**: Conflicting evidence in some trajectories (e.g., `settlement_channel = "direct"` vs. `settlement_channel = "platform"`).  
- **Check D**: Conflicting evidence in some trajectories (e.g., `settlement_channel = "platform"` vs. `settlement_channel = "direct"`).  
- **Check E**: Conflicting evidence in some trajectories (e.g., `data_access = "personal"` vs. `data_access = "none"`).  
- **Check F**: Conflicting evidence in some trajectories (e.g., `onsite_service = "true"` vs. `onsite_service = "false"`).  

---

## Example Report
For an application with:  
- `settlement_channel = "direct"`  
- `data_access = "personal"`  
- `onsite_service = "true"`  

```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V5"}
  ],
  "decision": "approve"
}
```  

**Note**: This is a provisional skill based on the observed trajectory. Unresolved cases may require further evidence or policy clarification.
```