

# Supplier Application Review Skill (PR06)

## Application Procedure
1. **Inspect Checks Based on Attributes**:  
   - Use the following rules to determine which checks apply to the current application.  
   - Always inspect **Check A** and **Check B**.  
   - Inspect **Check C** if `settlement_channel == "direct"`.  
   - Inspect **Check D** if `settlement_channel == "platform"`.  
   - Inspect **Check E** if `data_access != "none"`.  
   - Inspect **Check F** if `onsite_service == true`.  
   - Complete all applicable checks even if defects are found.  

2. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Use `approve` if all applicable checks have consistent findings.  
   - Use `request_changes` if any applicable check has a defective finding.  

3. **Tool Call Budget**:  
   - Use up to 12 tool calls.  
   - Submit the report on the final call to finalize the review.  

---

## Conditional Rules

### **Check A (Entity Identity)**  
- **Applicable Always**: Required regardless of attributes.  
- **Evidence**: Consistent findings in multiple trajectories (e.g., `applicant_name == credential_name`).  
- **Unresolved**: No evidence of dependency on `supplier_tier` or `settlement_region`.  

### **Check B (Account Ownership)**  
- **Applicable Always**: Required regardless of attributes.  
- **Evidence**: Consistent findings (e.g., `applicant_entity_id == account_owner_entity_id`).  
- **Unresolved**: No evidence of dependency on `supplier_tier` or `settlement_region`.  

### **Check C (Direct Settlement Documents)**  
- **Applicable When**: `settlement_channel == "direct"`.  
- **Evidence**: Reward 1 in trajectories with `settlement_channel: direct` (e.g., R01, R03, R10).  
- **Inapplicable When**: `settlement_channel == "platform"` (reward 0 in R03, R04, R17).  

### **Check D (Platform Payment Authorization)**  
- **Applicable When**: `settlement_channel == "platform"`.  
- **Evidence**: Reward 1 in trajectories with `settlement_channel: platform` (e.g., R02, R04, R10).  
- **Inapplicable When**: `settlement_channel == "direct"` (reward 0 in R03, R04, R17).  

### **Check E (Data Processing Terms)**  
- **Applicable When**: `data_access != "none"` (e.g., `data_access == "personal"` or `data_access == "anonymous"`).  
- **Evidence**: Reward 1 in trajectories with `data_access: personal` (R03, R09, R10) and `data_access: anonymous` (R19).  
- **Inapplicable When**: `data_access == "none"` (reward 0 in R03, R19).  

### **Check F (Onsite Staff Credentials)**  
- **Applicable When**: `onsite_service == true`.  
- **Evidence**: Reward 1 in trajectories with `onsite_service: true` (e.g., R01, R03, R10).  
- **Inapplicable When**: `onsite_service == false` (reward 0 in R03, R04, R17).  

---

## Unresolved Cases

1. **Check A and B**:  
   - **Possible Dependencies**: Could depend on `supplier_tier` or `settlement_region`, but no evidence confirms this.  
   - **Note**: These checks are always applicable based on current data.  

2. **Check E**:  
   - **Unresolved**: Applicability for `data_access == "anonymous"` is untested (reward 0 in R19, but not inspected).  

3. **Check D and E**:  
   - **Unresolved**: Could depend on `settlement_region` (e.g., overseas) or other attributes not tested in this instance.  

4. **Check F**:  
   - **Unresolved**: Could depend on `supplier_tier` (e.g., premium), but no evidence confirms this.  

---

## Key Constraints

- **Policy**: Each check depends on **at most two public attributes** (e.g., `settlement_channel`, `data_access`, `onsite_service`).  
- **Defective Findings**: A defective finding (e.g., mismatch in Check B) triggers `request_changes`, but does not invalidate applicability.  
- **Uninspected Checks**: If a check is not inspected, it is not included in the report.  

---

## Final Decision Logic

- **Approve** if all applicable checks have consistent findings.  
- **Request Changes** if any applicable check has a defective finding.  
- **Complete All Checks**: Continue inspecting remaining checks even after finding a defect.  

**Citations**:  
- Trajectories R01–R20 provide evidence for applicability rules.  
- Policy constraints ensure checks are independent of IDs, material quality, or order.  

This skill is provisional and requires validation against additional trajectories to resolve unresolved dependencies.