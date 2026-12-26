

```markdown
# Supplier Application Review Skill (PR04)

## Application Procedure
1. **Evaluate Attributes**:  
   - Extract `supplier_tier`, `data_access`, `settlement_channel`, `onsite_service`, and `settlement_region` from the application.  
   - Use these attributes to determine applicable checks (up to two attributes per check).  

2. **Select Applicable Checks**:  
   - Use the conditional rules below to identify checks that apply to the current application.  
   - Always inspect **Check A** (Entity identity) unconditionally.  

3. **Inspect Checks**:  
   - Perform inspections in any order, prioritizing checks with clear applicability (e.g., `settlement_channel == "direct"` for Check C).  
   - Complete all applicable checks even after finding defects.  

4. **Submit Report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `request_changes` if any finding is defective (e.g., `account_owner_mismatch`).  
   - Final decision: `approve` if all applicable checks pass.  

---

## Conditional Rules for Checks

### **Check A (Entity Identity)**  
- **Applicable Always**.  
- **Evidence**: Observed in all trajectories (e.g., R01, R02, R07, R10, R14, R15, R17, R19).  
- **Unresolved**: No attribute dependency confirmed, but may depend on unobserved factors (e.g., `settlement_region`).  

### **Check B (Account Ownership)**  
- **Applicable if** `supplier_tier == "premium"` **or** `supplier_tier == "standard"` (conflicting evidence).  
  - **R02**: Applied for `supplier_tier == "standard"` (reward 1).  
  - **R07**: Applied for `supplier_tier == "premium"` (reward 1).  
- **Unresolved**: No evidence confirms dependency on `supplier_tier` or other attributes.  

### **Check C (Direct Settlement Documents)**  
- **Applicable if** `settlement_channel == "direct"`.  
  - **R01, R05, R10, R14, R15, R17, R20**: Reward 1 for `settlement_channel == "direct"`.  
  - **R03**: Reward 0 for `settlement_channel == "platform"` (confirmed inapplicability).  
- **Unresolved**: No evidence for `settlement_channel == "platform"` applicability.  

### **Check D (Platform Payment Authorization)**  
- **Applicable if** `settlement_channel == "platform"`.  
  - **R05, R07, R10, R14, R15, R17, R20**: Reward 1 for `settlement_channel == "platform"`.  
  - **R03**: No evidence of applicability for `settlement_channel == "platform"`.  
- **Unresolved**: No evidence for `settlement_channel == "direct"` inapplicability.  

### **Check E (Data Processing Terms)**  
- **Applicable if** `data_access != "none"` (i.e., `personal` or `anonymous`).  
  - **R01, R02, R05, R07, R10, R14, R15, R19, R20**: Reward 1 for `data_access == "personal"` or `anonymous`.  
  - **R06**: Reward 0 for `data_access == "none"` (confirmed inapplicability).  
- **Unresolved**: No evidence for `supplier_tier` or `settlement_region` dependency.  

### **Check F (Onsite Staff Credentials)**  
- **Applicable if** `onsite_service == true`.  
  - **R01, R05, R07, R10, R14, R15, R17, R20**: Reward 1 for `onsite_service == true`.  
  - **R03**: Reward 0 for `onsite_service == false` (confirmed inapplicability).  
- **Unresolved**: No evidence for `supplier_tier` dependency.  

---

## Unresolved Cases

1. **Check B**:  
   - Conflicting evidence: `supplier_tier == "standard"` (R02) and `supplier_tier == "premium"` (R07) both triggered Check B.  
   - **Uncertainty**: No rule confirms dependency on `supplier_tier`.  

2. **Check E**:  
   - **Uncertainty**: Could depend on `supplier_tier` (e.g., `premium` requiring stricter checks), but no evidence confirms this.  

3. **Check D and F**:  
   - **Uncertainty**: Applicability for `settlement_channel == "direct"` or `onsite_service == false` remains untested.  

4. **Check A and B**:  
   - **Uncertainty**: May depend on unobserved attributes (e.g., `settlement_region`, `settlement_channel`).  

---

## Decision Logic
- **Approve** if all applicable checks pass (no defective findings).  
- **Request Changes** if any applicable check has a defective finding (e.g., `data_terms_missing`).  
- **Complete All Checks**: Even after defects are found, ensure all applicable checks are inspected.  

## Citations
- **Check A**: R01, R02, R07, R10, R14, R15, R17, R19, R20.  
- **Check B**: R02 (standard), R07 (premium).  
- **Check C**: R01, R05, R10, R14, R15, R17, R20.  
- **Check D**: R05, R07, R10, R14, R15, R17, R20.  
- **Check E**: R01, R02, R05, R07, R10, R14, R15, R19, R20.  
- **Check F**: R01, R05, R07, R10, R14, R15, R17, R20.  

This skill is provisional and requires further validation to resolve unresolved conditions.
```