

```markdown
# Supplier Application Review Skill for PR07

## Application Procedure

1. **Inspect Checks Based on Attributes**  
   - Always inspect **Check A** and **Check B** (entity identity and account ownership).  
   - Inspect **Check C** if `settlement_channel == "direct"`.  
   - Inspect **Check D** if `settlement_channel == "platform"`.  
   - Inspect **Check E** if `data_access == "personal"` or `data_access == "anonymous"`.  
   - Inspect **Check F** if `onsite_service == true`.  

2. **Submit Report**  
   - Include **all applicable checks** with their findings and evidence IDs from inspections.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  
   - Complete all applicable checks even if a defect is found.  
   - Reserve one call to finalize the submission.  

---

## Conditional Rules

### Check A (Entity Identity)  
- **Applicability**: Always required.  
- **Evidence**: Consistent entity name match between applicant and credential (reward 1 in multiple trajectories).  
- **Unresolved**: Could depend on `supplier_tier` (e.g., "premium") but no evidence confirms this.  

### Check B (Account Ownership)  
- **Applicability**: Always required.  
- **Evidence**: Consistent entity ID match between applicant and account owner (reward 1 in multiple trajectories).  
- **Unresolved**: Could depend on `supplier_tier` or `settlement_region` but no evidence confirms this.  

### Check C (Direct Settlement Documents)  
- **Applicability**: Required if `settlement_channel == "direct"`.  
- **Evidence**: Valid documents confirmed in trajectories where `settlement_channel == "direct"` (reward 1).  
- **Ruled Out**: Not applicable if `settlement_channel == "platform"` (reward 0 in R09).  

### Check D (Platform Payment Authorization)  
- **Applicability**: Required if `settlement_channel == "platform"`.  
- **Evidence**: Authorization verified in trajectories where `settlement_channel == "platform"` (reward 1).  
- **Ruled Out**: Not applicable if `settlement_channel == "direct"` (reward 0 in R09).  

### Check E (Data Processing Terms)  
- **Applicability**: Required if `data_access == "personal"` or `data_access == "anonymous"`.  
- **Evidence**: Terms confirmed for `purpose_limitation`, `access_control`, and `deletion` in trajectories with non-"none" data access (reward 1).  
- **Ruled Out**: Not applicable if `data_access == "none"` (reward 0 in R09).  

### Check F (Onsite Staff Credentials)  
- **Applicability**: Required if `onsite_service == true`.  
- **Evidence**: Valid credentials confirmed in trajectories with `onsite_service == true` (reward 1).  
- **Ruled Out**: Not applicable if `onsite_service == false` (reward 0 in R09).  

---

## Unresolved Cases

1. **Check A and B Dependencies**:  
   - Could depend on `supplier_tier` (e.g., "premium") or other attributes, but no conclusive evidence exists.  

2. **Check D and E Dependencies**:  
   - May depend on `settlement_region` (e.g., "overseas"), but this is untested.  

3. **Check C and F Dependencies**:  
   - Could depend on additional attributes (e.g., `settlement_region`), but no evidence confirms this.  

---

## Notes

- **Policy Constraints**: Each check is a Boolean function of **at most two attributes**, independent of IDs or material quality.  
- **Defective Material**: A defective finding (e.g., `account_owner_mismatch`) does not invalidate applicability; it only indicates a material defect.  
- **Uninspected Checks**: An uninspected check has no step label, but the policy requires all applicable checks to be inspected.  

---

## Citations

- **Check A**: Trajectory R01–R20 (reward 1 for entity name match).  
- **Check B**: Trajectory R01–R20 (reward 1 for entity ID match).  
- **Check C**: Trajectory R09 (reward 1 for `settlement_channel == "direct"`), R09 (reward 0 for `platform`).  
- **Check D**: Trajectory R09 (reward 1 for `platform`), R09 (reward 0 for `direct`).  
- **Check E**: Trajectory R09 (reward 1 for `data_access == "anonymous"`), R09 (reward 0 for `none`).  
- **Check F**: Trajectory R09 (reward 1 for `onsite_service == true`), R09 (reward 0 for `false`).  

---

## Final Decision Logic

- **Approve** if all applicable checks pass (no defective findings).  
- **Request Changes** if any applicable check has a defective finding.  
- **Complete All Checks**: Even after finding a defect, continue inspecting all applicable checks.  
``` 

This skill synthesizes the 20 source skills into a structured, executable guide. It prioritizes confirmed rules, notes unresolved dependencies, and ensures compliance with the fixed policy across applications.