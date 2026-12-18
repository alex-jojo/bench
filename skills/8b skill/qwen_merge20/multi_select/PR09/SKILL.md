

```markdown
# Supplier Application Review Skill for PR09

## Application Procedure
1. **Inspect All Applicable Checks** based on the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.
2. **Submit Report** with all applicable checks, findings, and evidence IDs. Use `approve` if all findings are consistent; otherwise, use `request_changes`.

## Conditional Rules

### **Check A (Entity Identity)**  
- **Applicable Always** (no attribute dependency).  
- **Evidence**: Always rewarded (reward=1) in multiple trajectories (R01, R02, R04, R09, R14, R16, R18, R19).  
- **Finding**: "consistent" if applicant name matches credential name.  

### **Check B (Account Ownership)**  
- **Applicable if** `supplier_tier == "standard"` (confirmed in R07, R13, R19).  
- **Evidence**: Rewarded (reward=1) when `supplier_tier == "standard"`.  
- **Finding**: "account_owner_mismatch" if entity IDs do not match.  

### **Check C (Direct Settlement Documents)**  
- **Applicable if** `settlement_channel == "direct"` (confirmed in R01, R02, R09, R14, R20).  
- **Evidence**: Rewarded (reward=1) when `settlement_channel == "direct"`.  
- **Finding**: "consistent" if documents are valid (certificate number, issuer verification, and validity on application date).  

### **Check D (Platform Payment Authorization)**  
- **Applicable if** `settlement_channel == "platform"` (confirmed in R01, R02, R08, R14).  
- **Evidence**: Rewarded (reward=1) when `settlement_channel == "platform"`.  
- **Finding**: "consistent" if authorized entity and signature verification are valid.  

### **Check E (Data Processing Terms)**  
- **Applicable if** `data_access == "personal"` (confirmed in R01, R02, R05, R09, R14, R18, R20).  
- **Evidence**: Rewarded (reward=1) when `data_access == "personal"`.  
- **Finding**: "consistent" if purpose limitations, access controls, and deletion terms are present.  

### **Check F (Onsite Staff Credentials)**  
- **Applicable if** `onsite_service == true` (confirmed in R01, R03, R05, R09, R14, R16, R18, R19).  
- **Evidence**: Rewarded (reward=1) when `onsite_service == true`.  
- **Finding**: "consistent" if staff credentials and employer are valid.  

## Unresolved Cases
- **Check B**: Could depend on other attributes (e.g., `settlement_region` or `data_access`), but no evidence confirms this.  
- **Check D**: May depend on `data_access` (e.g., `data_access == "personal"`), but no evidence confirms this.  
- **Check E**: Could depend on `supplier_tier` (e.g., `supplier_tier == "premium"`), but no evidence confirms this.  
- **Check C/D**: No evidence rules out dependency on `settlement_region` (e.g., "overseas" or "domestic").  
- **Check F**: Could depend on `supplier_tier` (e.g., `supplier_tier == "premium"`), but no evidence confirms this.  

## Notes
- **Defective Material**: A defective finding (e.g., "account_owner_mismatch" or "direct_settlement_material_invalid") does not invalidate applicability but may trigger a `request_changes` decision.  
- **Fixed Policy**: Rules apply uniformly across all applications.  
- **Untested Possibilities**: Some checks (e.g., D, E, F) may depend on additional attributes not fully tested in the provided trajectories.  

## Citations
- **Check A**: R01, R02, R04, R09, R14, R16, R18, R19.  
- **Check B**: R07, R13, R19.  
- **Check C**: R01, R02, R09, R14, R20.  
- **Check D**: R01, R02, R08, R14.  
- **Check E**: R01, R02, R05, R09, R14, R18, R20.  
- **Check F**: R01, R03, R05, R09, R14, R16, R18, R19.  

This skill synthesizes all observed rules, preserves unresolved cases, and ensures compliance with the fixed policy. Further testing is required for unexplored attribute combinations.
```