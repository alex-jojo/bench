

# Supplier Application Review Skill

## **Application Procedure**
1. **Determine Attributes**: Extract `supplier_tier`, `settlement_channel`, `data_access`, `onsite_service`, and `settlement_region` from the application.  
2. **Inspect Applicable Checks**:  
   - **Check A (Entity Identity)**: Always required (confirmed by R01, R03, R05, R11, R15, R17).  
   - **Check B (Account Ownership)**: Required if `supplier_tier == "premium"` (R01, R02, R04, R05, R10, R15, R17) or `settlement_region == "overseas"` (R02).  
   - **Check C (Direct Settlement Documents)**: Required if `settlement_channel == "direct"` (R01, R04, R08, R15).  
   - **Check D (Platform Payment Authorization)**: Required if `settlement_channel == "platform"` (R01, R02, R04, R05, R09, R17).  
   - **Check E (Data Processing Terms)**: Required if `data_access != "none"` (R01, R04, R05, R06, R07, R10, R15).  
   - **Check F (Onsite Staff Credentials)**: Required if `onsite_service == true` (R01, R04, R05, R08, R10, R15).  
3. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  
   - Complete all applicable checks even after finding a defect.  

---

## **Conditional Rules**
### **Check A (Entity Identity)**  
- **Applicability**: Always required.  
- **Evidence**: Inspected in R01 (reward 1), R03 (reward 1), R05 (reward 1), R11 (reward 1), R15 (reward 1), R17 (reward 1).  
- **Unresolved**: No attribute dependency confirmed, but consistently rewarded.  

### **Check B (Account Ownership)**  
- **Applicability**:  
  - Required if `supplier_tier == "premium"` (R01, R04, R05, R10, R15, R17).  
  - Required if `settlement_region == "overseas"` (R02).  
- **Conflict Resolution**: Prioritize `supplier_tier` over `settlement_region` based on higher evidence count.  
- **Unresolved**: No data for `supplier_tier == "standard"` or `settlement_region == "domestic"`.  

### **Check C (Direct Settlement Documents)**  
- **Applicability**: Required if `settlement_channel == "direct"` (R01, R04, R08, R15).  
- **Conflict**: Not required for `settlement_channel == "platform"` (R01, R04).  
- **Unresolved**: No data for `settlement_region` dependency.  

### **Check D (Platform Payment Authorization)**  
- **Applicability**: Required if `settlement_channel == "platform"` (R01, R02, R04, R05, R09, R17).  
- **Conflict**: Not required for `settlement_channel == "direct"` (R01, R04).  
- **Unresolved**: No data for `settlement_region` dependency.  

### **Check E (Data Processing Terms)**  
- **Applicability**: Required if `data_access != "none"` (R01, R04, R05, R06, R07, R10, R15).  
- **Conflict**: Not required for `data_access == "none"` (R01, R09).  
- **Unresolved**: No data for `supplier_tier` dependency.  

### **Check F (Onsite Staff Credentials)**  
- **Applicability**: Required if `onsite_service == true` (R01, R04, R05, R08, R10, R15).  
- **Conflict**: Not required for `onsite_service == false` (R01, R04).  
- **Unresolved**: No data for `supplier_tier` or `data_access` dependency.  

---

## **Unresolved Cases**
1. **Check B**: Could depend on `settlement_region == "overseas"` (R02) or `supplier_tier == "premium"` (R01, R04, R05, R10, R15, R17).  
2. **Check C/D**: No data confirms dependency on `settlement_region`.  
3. **Check E**: No data confirms dependency on `supplier_tier`.  
4. **Check B/F**: No evidence for non-premium tiers or `onsite_service == false`.  

---

## **Citations**
- **Check A**: R01 (step 1), R03 (step 1), R05 (step 5), R11 (step 5), R15 (step 6), R17 (step 4).  
- **Check B**: R01 (step 2), R02 (step 5), R04 (step 2), R05 (step 2), R10 (step 1), R15 (step 4), R17 (step 3).  
- **Check C**: R01 (step 3), R04 (step 6), R08 (step 5), R15 (step 1).  
- **Check D**: R01 (step 3), R02 (step 4), R04 (step 4), R05 (step 1), R09 (step 2), R17 (step 6).  
- **Check E**: R01 (step 2), R04 (step 5), R05 (step 3), R06 (step 2), R07 (step 3), R10 (step 1), R15 (step 2).  
- **Check F**: R01 (step 4), R04 (step 3), R05 (step 4), R08 (step 3), R10 (step 4), R15 (step 3).  

---

## **Decision Logic**
- **Approve**: If all applicable checks have consistent findings (e.g., "consistent" or "terms_present").  
- **Request Changes**: If any applicable check has a defective finding (e.g., "account_owner_mismatch", "data_terms_missing").  
- **Complete All Checks**: Continue inspecting even after defects are found.  

---

## **Notes**
- **Policy Constraints**: Each check depends on **at most two attributes** (e.g., Check B depends on `supplier_tier` or `settlement_region`).  
- **Material Validity**: Applicability is **independent of material quality** (e.g., Check B was applicable even with a mismatch).  
- **Unresolved Cases**: Rules for Check C, D, E, and B/F require further testing with additional trajectories.  

This skill is provisional and must be validated against additional trajectories to confirm edge cases.