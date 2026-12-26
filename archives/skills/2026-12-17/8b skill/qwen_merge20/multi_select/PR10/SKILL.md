

# Supplier Application Check Applicability Rules

## Supported Rules

### Check A (Entity Identity)  
- **Applicability**: Always required.  
- **Condition**: Applicant's name must match the credential name.  
- **Evidence**: Observed in multiple trajectories (R01, R02, R03, R10, R13, R18) with consistent findings (e.g., "consistent" or "subject_identity_mismatch").  
- **Unresolved**: No evidence confirms or denies dependency on attributes like `supplier_tier`.  

### Check B (Account Ownership)  
- **Applicability**: Required if `account_owner_entity_id` matches `applicant_entity_id`.  
- **Condition**: Entity IDs must be identical.  
- **Evidence**: Confirmed in R01 (step 1), R02 (step 1), R03 (step 1), and R05 (step 3).  
- **Unresolved**: Could also depend on `supplier_tier` (premium) or `settlement_region` (overseas), but no evidence confirms this.  

### Check C (Direct Settlement Documents)  
- **Applicability**: Required if `settlement_channel` is **direct**.  
- **Condition**: Verify document number, issuer verification, and validity on the application date.  
- **Evidence**: Confirmed in R02 (step 3), R03 (step 3), and R06 (step 2).  
- **Unresolved**: No evidence confirms applicability for `settlement_channel` = "platform".  

### Check D (Platform Payment Authorization)  
- **Applicability**: Required if `settlement_channel` is **platform**.  
- **Condition**: Verify authorizing entity and signature verification record.  
- **Evidence**: Confirmed in R02 (step 4), R04 (step 3), and R06 (step 1).  
- **Unresolved**: No evidence confirms applicability for `settlement_channel` = "direct".  

### Check E (Data Processing Terms)  
- **Applicability**: Required if `data_access` is **personal**.  
- **Condition**: Ensure purpose limitations, access controls, and deletion terms are all present.  
- **Evidence**: Confirmed in R01 (step 3), R03 (step 3), and R09 (step 2).  
- **Unresolved**: Could also depend on `supplier_tier` = "premium", but no evidence confirms this.  

### Check F (Onsite Staff Credentials)  
- **Applicability**: Required if `onsite_service` is **true**.  
- **Condition**: Verify staff member's employer and credential validity.  
- **Evidence**: Confirmed in R02 (step 4), R03 (step 4), and R05 (step 1).  
- **Unresolved**: Could also depend on `supplier_tier` = "premium", but no evidence confirms this.  

---

## Procedure for New Applications

1. **Inspect Check A**: Always required.  
2. **Inspect Check B**: If `account_owner_entity_id` matches `applicant_entity_id`.  
3. **Inspect Check C**: If `settlement_channel` is **direct**.  
4. **Inspect Check D**: If `settlement_channel` is **platform**.  
5. **Inspect Check E**: If `data_access` is **personal**.  
6. **Inspect Check F**: If `onsite_service` is **true**.  
7. **Submit Report**: Include all applicable checks with findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., "account_owner_mismatch" or "data_terms_missing").  
   - Complete all applicable checks even after defects.  

---

## Reservations

- **Check E**: Applicability may depend on `supplier_tier` = "premium" (unconfirmed).  
- **Check C/D**: No evidence confirms applicability for `settlement_channel` = "platform" or "direct" beyond observed cases.  
- **Check A/B**: Could depend on unobserved attributes like `supplier_tier` or `settlement_region`.  

---

## Unresolved Cases

- **Check C/D**: Rules for `settlement_channel` = "platform" or "direct" remain untested in other scenarios.  
- **Check E**: Applicability for `data_access` = "anonymous" or "none" is unconfirmed.  
- **Check A/B**: Dependency on `supplier_tier` or `settlement_region` is unresolved.  

---

## Citations

- **Check A**: R01 (step 2), R02 (step 2), R03 (step 2), R10 (step 1), R13 (step 1), R18 (step 1).  
- **Check B**: R01 (step 1), R02 (step 1), R03 (step 1), R05 (step 3).  
- **Check C**: R02 (step 3), R03 (step 3), R06 (step 2).  
- **Check D**: R02 (step 4), R04 (step 3), R06 (step 1).  
- **Check E**: R01 (step 3), R03 (step 3), R09 (step 2).  
- **Check F**: R02 (step 4), R03 (step 4), R05 (step 1).  

This skill synthesizes all observed rules while preserving unresolved cases and ensuring clear, executable steps for the agent.