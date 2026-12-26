

```markdown
# Supplier Application Review Skill for PR03

## Application Procedure

1. **Extract Attributes**: Identify `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Determine Applicable Checks**: Use the following rules to select checks.  
3. **Inspect Checks**: Perform `inspect` calls for all applicable checks in any order. Collect findings and evidence IDs.  
4. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  
   - Reserve one call to submit the final report.  

---

## Conditional Rules

### **Check A (Entity Identity)**  
- **Applies when**:  
  - `supplier_tier == "premium"` (R01, R02, R05, R10, R15).  
  - Always applicable (R03, R04, R07, R14, R17).  
- **Evidence**:  
  - Reward 1 in R01 (premium tier), R02 (always), R03 (always), R04 (personal data), R05 (premium tier), R07 (always), R10 (premium tier), R14 (always), R17 (always).  
- **Unresolved**: May depend on unobserved attributes (e.g., `settlement_region`, `settlement_channel`).  

### **Check B (Account Ownership)**  
- **Applies when**:  
  - `supplier_tier == "premium"` (R01, R05, R10, R15).  
  - `settlement_region == "domestic"` and `onsite_service == true` (R20).  
  - Always applicable (R03, R04, R07, R14, R17).  
- **Evidence**:  
  - Reward 1 in R01 (premium tier), R03 (always), R04 (personal data), R07 (always), R10 (premium tier), R14 (always), R17 (always).  
- **Unresolved**: May depend on `settlement_region` or `data_access` (R20).  

### **Check C (Direct Settlement Documents)**  
- **Applies when**:  
  - `settlement_channel == "direct"` (R02, R04, R09, R10, R15).  
- **Does not apply when**:  
  - `settlement_channel == "platform"` (R01, R02, R03, R04, R07, R09, R10, R15).  
- **Evidence**:  
  - Reward 1 in R02 (direct), R04 (direct), R09 (direct), R10 (direct), R15 (direct).  
  - Reward 0 in R01 (platform), R02 (platform), R03 (domestic), R04 (platform), R07 (platform), R09 (platform), R10 (platform), R15 (platform).  
- **Unresolved**: May depend on `settlement_region` (R03).  

### **Check D (Platform Payment Authorization)**  
- **Applies when**:  
  - `settlement_channel == "platform"` (R02, R04, R09, R10, R15).  
- **Does not apply when**:  
  - `settlement_channel == "direct"` (R01, R02, R03, R04, R07, R09, R10, R15).  
- **Evidence**:  
  - Reward 1 in R02 (platform), R04 (platform), R09 (platform), R10 (platform), R15 (platform).  
  - Reward 0 in R01 (direct), R02 (direct), R03 (direct), R04 (direct), R07 (direct), R09 (direct), R10 (direct), R15 (direct).  
- **Unresolved**: May depend on `settlement_region` (R03).  

### **Check E (Data Processing Terms)**  
- **Applies when**:  
  - `data_access == "personal"` (R04, R05, R09, R10, R15).  
  - `data_access == "anonymous"` and `supplier_tier == "standard"` (R05).  
- **Does not apply when**:  
  - `data_access == "none"` (R03, R06, R10, R12).  
- **Evidence**:  
  - Reward 1 in R04 (personal), R05 (anonymous + standard), R09 (personal), R10 (personal), R15 (personal).  
  - Reward 0 in R03 (none), R06 (none), R10 (none), R12 (none).  
- **Unresolved**: May depend on `supplier_tier` (R05).  

### **Check F (Onsite Staff Credentials)**  
- **Applies when**:  
  - `onsite_service == true` (R02, R04, R05, R09, R10, R15).  
- **Does not apply when**:  
  - `onsite_service == false` (R01, R03, R06, R07, R09, R10, R12).  
- **Evidence**:  
  - Reward 1 in R02 (true), R04 (true), R05 (true), R09 (true), R10 (true), R15 (true).  
  - Reward 0 in R01 (false), R03 (false), R06 (false), R07 (false), R09 (false), R10 (false), R12 (false).  
- **Unresolved**: May depend on `supplier_tier` (R05).  

---

## Unresolved Cases

1. **Check A**: May depend on `settlement_region`, `settlement_channel`, or other attributes not observed.  
2. **Check C/D**: Applicability depends on `settlement_region` (R03).  
3. **Check E**: May depend on `supplier_tier` (R05).  
4. **Check F**: May depend on `supplier_tier` (R05).  
5. **Check B**: May depend on `settlement_region` (R20).  

---

## Notes

- **Conflicts**:  
  - Check A's applicability is ambiguous (premium tier vs. always).  
  - Check B's applicability depends on multiple conditions (tier, region, service).  
- **Material Defects**: Defective findings (e.g., `account_owner_mismatch`) do not invalidate applicability but trigger `request_changes`.  
- **Policy**: Each check depends on at most two attributes, independent of IDs or order.  

## Citations

- **Check A**: R01, R02, R03, R04, R05, R07, R10, R14, R17.  
- **Check B**: R01, R02, R03, R04, R05, R10, R15, R20.  
- **Check C**: R02, R03, R04, R09, R10, R15.  
- **Check D**: R02, R04, R09, R10, R15.  
- **Check E**: R04, R05, R09, R10, R15.  
- **Check F**: R02, R04, R05, R09, R10, R15.  

This skill is provisional and requires further validation to resolve unresolved dependencies.  
```