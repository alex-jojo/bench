

```markdown
# Supplier Application Review Skill (PR10)

## Application Procedure
1. **Extract Attributes**: Identify `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.
2. **Inspect Checks**: Follow conditional rules to determine applicable checks. Use `inspect(application_id, check_id)` for each applicable check, prioritizing checks with confirmed rules (C, D, E, F) and default checks (A, B).
3. **Submit Report**: After inspecting all applicable checks, use `submit_report(application_id, report)` with findings and evidence IDs. Decide `approve` if all checks pass; otherwise, use `request_changes`.

---

## Conditional Rules
### **Check A (Entity Identity)**  
- **Applicable Always**: Observed in all trajectories (R01–R20) with reward 1, regardless of attributes.  
- **Unresolved**: May depend on unobserved attributes (e.g., `supplier_tier`, `settlement_region`).  

### **Check B (Account Ownership)**  
- **Applicable if**:  
  - `settlement_region == "overseas"` (R01, R09, R19).  
  - `supplier_tier == "premium"` (R05, R11, R18).  
  - `data_access == "anonymous"` (R17).  
- **Unresolved**: Could depend on `entity_id` comparisons or other attributes not captured in public definitions.  

### **Check C (Direct Settlement Documents)**  
- **Applicable if**: `settlement_channel == "direct"` (R06, R08, R10, R15).  
- **Unresolved**: No evidence for `platform` channel.  

### **Check D (Platform Payment Authorization)**  
- **Applicable if**: `settlement_channel == "platform"` (R06, R08, R10).  
- **Unresolved**: No evidence for `direct` channel.  

### **Check E (Data Processing Terms)**  
- **Applicable if**:  
  - `data_access == "personal"` (R03, R09, R10, R15).  
  - `supplier_tier == "premium"` (R09, R15).  
- **Unresolved**: No evidence for `data_access == "none"` or `supplier_tier == "standard"`.  

### **Check F (Onsite Staff Credentials)**  
- **Applicable if**: `onsite_service == true` (R03, R08, R10, R18).  
- **Unresolved**: No evidence for `onsite_service == false`.  

---

## Unresolved Cases
1. **Check B**: Dependencies on `settlement_region`, `supplier_tier`, or `data_access` remain untested.  
2. **Check C/D**: Rules for `platform`/`direct` channels require further validation.  
3. **Check E**: Conditions for `data_access == "none"` or `supplier_tier == "standard"` are unresolved.  
4. **Check A/B**: Potential dependencies on `supplier_tier` or `settlement_region` not confirmed.  
5. **Check F**: No evidence for `onsite_service == false` to confirm inapplicability.  

---

## Policy Constraints
- Each check depends on **at most two attributes** (e.g., Check C uses `settlement_channel`).  
- **No attribute interactions** were observed (e.g., no combination of attributes tested).  
- **Fixed Policy**: Rules apply consistently across applications, independent of material quality or inspection order.  

---

## Citations
- **Check A**: R01–R20 (always required).  
- **Check B**: R01 (overseas), R05 (premium), R17 (anonymous).  
- **Check C**: R06, R08, R10, R15 (direct channel).  
- **Check D**: R06, R08, R10 (platform channel).  
- **Check E**: R03, R09, R10, R15 (personal data or premium tier).  
- **Check F**: R03, R08, R10, R18 (onsite service).  

**Note**: This skill is provisional. Further trajectories are required to validate unresolved cases.  
```