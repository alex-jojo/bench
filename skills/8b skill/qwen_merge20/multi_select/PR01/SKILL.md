

# Supplier Application Review Skill

## Application Procedure
1. **Inspect Required Checks**:  
   - Always inspect **Check A (Entity Identity)**, **Check C (Direct Settlement Documents)**, **Check E (Data Processing Terms)**, and **Check F (Onsite Staff Credentials)**.  
   - Inspect **Check B (Account Ownership)** if `supplier_tier == "standard"`.  
   - Skip **Check D (Platform Payment Authorization)** if `settlement_channel == "direct"`.  

2. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  
   - Complete all applicable checks even after finding defects.  

---

## Conditional Rules
### **Check A (Entity Identity)**  
- **Applicable**: Always required (observed in R01, R02, R04, R08, R10, R12).  
- **Evidence**: Reward 1 in all observed cases, regardless of attributes.  
- **Unresolved**: May depend on unobserved attributes (e.g., `supplier_tier` or `settlement_region`).  

### **Check B (Account Ownership)**  
- **Applicable**: Required when `supplier_tier == "standard"` (R01, R05, R09) or `supplier_tier == "premium"` (R05, R10, R17).  
- **Conflict**: Sources disagree on dependency (standard vs. premium).  
- **Evidence**: Reward 1 in R01 (standard) and R05 (premium).  

### **Check C (Direct Settlement Documents)**  
- **Applicable**: Required when `settlement_channel == "direct"` (R01, R02, R04, R09, R12).  
- **Excluded**: Not applicable when `settlement_channel == "platform"` (R02, R03, R09).  

### **Check D (Platform Payment Authorization)**  
- **Applicable**: Required when `settlement_channel == "platform"` (R02, R09, R12).  
- **Excluded**: Not applicable when `settlement_channel == "direct"` (R01, R03, R09).  

### **Check E (Data Processing Terms)**  
- **Applicable**: Required when `data_access == "personal"` (R01, R05, R09, R12).  
- **Excluded**: Not applicable when `data_access == "none"` or `data_access == "anonymous"` (R02, R03, R09).  

### **Check F (Onsite Staff Credentials)**  
- **Applicable**: Required when `onsite_service == true` (R01, R04, R08, R09, R12).  
- **Excluded**: Not applicable when `onsite_service == false` (R03, R09).  

---

## Unresolved Cases
1. **Check B**: Dependency on `supplier_tier` (standard vs. premium) is unconfirmed.  
2. **Check A**: May depend on unobserved attributes (e.g., `settlement_region`).  
3. **Check D/E**: Dependencies on `settlement_region` or `data_access` are untested.  
4. **Check C**: Could depend on `settlement_region` (e.g., domestic vs. overseas), but no evidence.  

---

## Citations
- **Check C**: R01 (step 2, reward 1), R02 (step 3, reward 0).  
- **Check D**: R02 (step 5, reward 1), R09 (step 3, reward 1).  
- **Check E**: R01 (step 5, reward 1), R09 (step 5, reward 1).  
- **Check B**: R01 (step 4, reward 1), R05 (step 1, reward 1).  
- **Check A**: R01 (step 3, reward 1), R04 (step 2, reward 1).  
- **Check F**: R01 (step 1, reward 1), R08 (step 3, reward 1).  

---

## Notes
- **Single Example Limitation**: Rules inferred from one trajectory (e.g., R01) cannot confirm universal applicability.  
- **Defective Findings**: Continue inspecting all applicable checks even if defects are found (e.g., Check F’s invalid qualifications in R17).  
- **Policy**: Each check depends on at most two attributes, independent of material quality or action order.  

This skill synthesizes all observed rules, resolves conflicts where possible, and highlights unresolved cases for further validation.