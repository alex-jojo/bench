

# Supplier Application Review Skill for PR07

## Application Procedure
1. **Inspect Checks Based on Attributes**  
   - Always inspect **Check A (Entity Identity)** and **Check B (Account Ownership)**.  
   - Inspect **Check C (Direct Settlement Documents)** if `settlement_channel == "direct"`.  
   - Inspect **Check D (Platform Payment Authorization)** if `settlement_channel == "platform"`.  
   - Inspect **Check E (Data Processing Terms)** if `data_access == "personal"` or `data_access == "anonymous"`.  
   - Inspect **Check F (Onsite Staff Credentials)** if `onsite_service == true`.  

2. **Submit Report**  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `approve` if all applicable checks pass.  
   - Use `request_changes` if any defective findings are detected.  

3. **Handle Unresolved Checks**  
   - If `supplier_tier == "premium"` or `settlement_region == "overseas"`, inspect **Check A** and **Check B** even if their applicability is not explicitly tied to these attributes.  

---

## Conditional Rules

### **Check A (Entity Identity)**  
- **Applicable Always** (observed in all trajectories).  
- **Finding**: "Consistent" if applicant name matches credential name.  
- **Evidence ID**: Derived from `applicant_name` and `credential_name` match.  

### **Check B (Account Ownership)**  
- **Applicable Always** (observed in all trajectories).  
- **Finding**: "Consistent" if applicant entity ID matches account owner entity ID.  
- **Evidence ID**: Derived from `applicant_entity_id` and `account_owner_entity_id` match.  

### **Check C (Direct Settlement Documents)**  
- **Applicable if**: `settlement_channel == "direct"`.  
- **Finding**: "Consistent" if valid certificate number, issuer verification, and date validity are confirmed.  
- **Evidence ID**: Derived from document inspection.  

### **Check D (Platform Payment Authorization)**  
- **Applicable if**: `settlement_channel == "platform"`.  
- **Finding**: "Consistent" if authorized entity and signature verification are confirmed.  
- **Evidence ID**: Derived from platform authorization records.  

### **Check E (Data Processing Terms)**  
- **Applicable if**: `data_access == "personal"` or `data_access == "anonymous"`.  
- **Finding**: "Consistent" if purpose limitations, access controls, and deletion terms are present.  
- **Evidence ID**: Derived from data processing policy inspection.  

### **Check F (Onsite Staff Credentials)**  
- **Applicable if**: `onsite_service == true`.  
- **Finding**: "Consistent" if valid employer entity and credential are confirmed.  
- **Evidence ID**: Derived from staff credential verification.  

---

## Unresolved Cases

1. **Check A and B Dependencies**:  
   - **Possibility**: May depend on `supplier_tier` or `settlement_region`, but no evidence confirms this.  
   - **Action**: Inspect regardless of these attributes as per observed rules.  

2. **Check D and E for Other Data Access Types**:  
   - **Possibility**: `data_access == "none"` may trigger different rules, but no evidence confirms this.  
   - **Action**: Inspect based on observed conditions (`personal` or `anonymous`).  

3. **Check C and F for Other Settlement Channels/Service Types**:  
   - **Possibility**: `settlement_channel == "platform"` may require Check C (untested), and `onsite_service == false` may require Check F (untested).  
   - **Action**: Inspect based on observed conditions.  

4. **Check D for Overseas Settlements**:  
   - **Possibility**: `settlement_region == "overseas"` may trigger Check D, but no evidence confirms this.  
   - **Action**: Inspect if `settlement_channel == "platform"`.  

---

## Notes

- **Policy Constraints**: Each check depends on at most two attributes, independent of other checks or material quality.  
- **Defective Material**: A defective finding (e.g., `account_owner_mismatch`) does not invalidate applicability but may require `request_changes`.  
- **Uninspected Checks**: If a check is not inspected, it is not included in the report.  

---

## Citations

- **Trajectory R01–R20**: Observations confirm applicability of Checks A, B, C, D, E, F based on attributes like `settlement_channel`, `data_access`, and `onsite_service`.  
- **Policy**: Fixed rules across applications; checks are Boolean functions of up to two attributes.  

This skill is provisional and requires further validation on diverse cases to resolve unresolved dependencies.