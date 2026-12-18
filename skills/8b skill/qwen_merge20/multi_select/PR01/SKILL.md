

# Supplier Application Review Skill

## Application Procedure

1. **Initial Inspection**  
   - Always inspect **Check A**, **C**, **E**, and **F**.  
   - Inspect **Check B** if `supplier_tier == "standard"`.  
   - Skip **Check D** if `settlement_channel == "direct"`.  

2. **Conditional Inspections**  
   - **Check D** (Platform payment authorization): Inspect if `settlement_channel == "platform"` (observed in R02, R09).  
   - **Check B** (Account ownership): Inspect if `supplier_tier == "premium"` (observed in R05, R10).  
   - **Check E** (Data processing terms): Inspect if `data_access == "personal"` (observed in R03, R09).  

3. **Defective Findings**  
   - If any check has a defective finding (e.g., `account_owner_mismatch`, `onsite_qualification_invalid`), include it in the report and continue inspecting other checks.  

4. **Final Decision**  
   - Use `approve` if all applicable checks have consistent findings.  
   - Use `request_changes` if any applicable check has a defective finding.  

---

## Conditional Rules

### **Check A (Entity Identity)**  
- **Applicable**: Always required (observed in R01, R04, R08).  
- **Attributes**: No explicit dependency (observed in R04, R08).  
- **Evidence**: Trajectory R04 (step 2, reward=1).  

### **Check B (Account Ownership)**  
- **Applicable**:  
  - `supplier_tier == "standard"` (observed in R01, R02).  
  - `supplier_tier == "premium"` (observed in R05, R10).  
- **Attributes**: `supplier_tier` (standard/premium).  
- **Evidence**: Trajectory R01 (step 4, reward=1); R05 (step 1, reward=1).  

### **Check C (Direct Settlement Documents)**  
- **Applicable**: `settlement_channel == "direct"` (observed in R01, R03, R04).  
- **Inapplicable**: `settlement_channel == "platform"` (observed in R02, R03).  
- **Evidence**: Trajectory R01 (step 2, reward=1); R02 (step 3, reward=0).  

### **Check D (Platform Payment Authorization)**  
- **Applicable**: `settlement_channel == "platform"` (observed in R02, R09).  
- **Inapplicable**: `settlement_channel == "direct"` (observed in R01, R03).  
- **Evidence**: Trajectory R02 (step 5, reward=1); R03 (step 3, reward=0).  

### **Check E (Data Processing Terms)**  
- **Applicable**: `data_access == "personal"` (observed in R03, R09).  
- **Inapplicable**: `data_access == "none"` or `anonymous` (observed in R02, R03).  
- **Evidence**: Trajectory R03 (step 5, reward=1); R02 (step 4, reward=0).  

### **Check F (Onsite Staff Credentials)**  
- **Applicable**: `onsite_service == true` (observed in R01, R03, R04).  
- **Inapplicable**: `onsite_service == false` (observed in R02, R03).  
- **Evidence**: Trajectory R01 (step 1, reward=1); R02 (step 6, reward=0).  

---

## Unresolved Cases

1. **Check B**:  
   - Dependency on `supplier_tier` is inferred but untested for other tiers (e.g., `premium`).  
   - No evidence confirms or denies dependency on `data_access` or `settlement_region`.  

2. **Check D**:  
   - Zero reward in R01 (step 6) may reflect a policy exclusion for `settlement_channel == "direct"`, but this is not universally confirmed.  

3. **Check E**:  
   - Inapplicability for `data_access == "anonymous"` is observed, but no evidence rules out exceptions.  

4. **Check A**:  
   - May depend on unobserved attributes (e.g., `supplier_tier`, `settlement_region`).  

---

## Citations

- **Check C**: Trajectory R01 (step 2, reward=1); R02 (step 3, reward=0).  
- **Check D**: Trajectory R02 (step 5, reward=1); R03 (step 3, reward=0).  
- **Check E**: Trajectory R03 (step 5, reward=1); R02 (step 4, reward=0).  
- **Check B**: Trajectory R01 (step 4, reward=1); R05 (step 1, reward=1).  

---

## Notes

- **Single Example Limitation**: A single trajectory cannot establish universal rules (e.g., Check B may depend on `settlement_region`).  
- **Defective Findings**: Include defective findings in the report but continue inspecting other checks.  
- **Unresolved Dependencies**: Rules for Checks A, B, E, and D require further validation.  

This skill is provisional and must be validated against additional trajectories to confirm generalizability.