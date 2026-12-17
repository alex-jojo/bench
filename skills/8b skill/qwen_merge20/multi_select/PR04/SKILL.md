

# Supplier Application Review Skill

## Application Procedure

1. **Inspect Checks Based on Attributes**  
   - Always inspect **Check A (Entity Identity)** (no attribute dependency observed).  
   - Inspect **Check B (Account Ownership)** if `supplier_tier == "premium"` or `applicant_entity_id != account_owner_entity_id`.  
   - Inspect **Check C (Direct Settlement Documents)** if `settlement_channel == "direct"` **and** `data_access != "none"`.  
   - Inspect **Check D (Platform Payment Authorization)** if `settlement_channel == "platform"`.  
   - Inspect **Check E (Data Processing Terms)** if `data_access != "none"` (i.e., "personal" or "anonymous").  
   - Inspect **Check F (Onsite Staff Credentials)** if `onsite_service == true`.  

2. **Submit Report**  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `request_changes` if any defective findings (e.g., "data_terms_missing" or "account_owner_mismatch") are detected.  
   - Reserve one call for submission.  

---

## Conditional Rules

### **Check A (Entity Identity)**  
- **Applicability**: Always required (observed in all trajectories).  
- **Evidence**: Consistent findings when applicant name matches credential (e.g., `applicant_name == credential_name`).  
- **Unresolved**: No attribute dependency confirmed, but may depend on unobserved factors.  

### **Check B (Account Ownership)**  
- **Applicability**:  
  - If `supplier_tier == "premium"` (observed in R01, R05, R12).  
  - If `applicant_entity_id != account_owner_entity_id` (observed in R19).  
- **Unresolved**: Conflicting evidence suggests dependency on `supplier_tier` or `entity_id` mismatch.  

### **Check C (Direct Settlement Documents)**  
- **Applicability**:  
  - If `settlement_channel == "direct"` **and** `data_access != "none"` (observed in R06, R12).  
- **Unresolved**: In R04, check C was inapplicable when `settlement_channel == "direct"` and `data_access == "none"`.  

### **Check D (Platform Payment Authorization)**  
- **Applicability**: If `settlement_channel == "platform"` (observed in R05, R13, R17).  
- **Unresolved**: No evidence for `settlement_region` dependency.  

### **Check E (Data Processing Terms)**  
- **Applicability**: If `data_access != "none"` (observed in R05, R12, R19).  
- **Unresolved**: In R06, check E was inapplicable when `data_access == "none"`.  

### **Check F (Onsite Staff Credentials)**  
- **Applicability**: If `onsite_service == true` (observed in R05, R12, R17).  
- **Unresolved**: In R04, check F was inapplicable when `onsite_service == false`.  

---

## Unresolved Cases

1. **Check A**: No explicit attribute dependency confirmed; may always apply.  
2. **Check B**: Conflicting rules based on `supplier_tier` or `entity_id` mismatch.  
3. **Check C**: Applicability may depend on `data_access` (e.g., "personal" or "anonymous").  
4. **Check D**: No evidence for `settlement_region` dependency.  
5. **Check E**: No evidence for `supplier_tier` dependency.  

---

## Citations

- **Check A**: R02, R05, R09, R12, R16.  
- **Check B**: R01, R05, R12, R19.  
- **Check C**: R06, R12, R15.  
- **Check D**: R05, R13, R17.  
- **Check E**: R05, R12, R19.  
- **Check F**: R05, R12, R17.  

---

## Decision Logic

- **Approve** if all applicable checks are consistent (e.g., Check A and B findings are "consistent").  
- **Request Changes** if any check has a defective finding (e.g., Check E's "data_terms_missing").  
- Complete remaining checks even after finding a defect.  

---

## Notes

- A single example cannot confirm universal rules (e.g., Check A may always apply).  
- Conflicting rules (e.g., Check B) require further testing to resolve.  
- Uninspected checks (e.g., Check C for `data_access == "none"`) may depend on unobserved attributes.