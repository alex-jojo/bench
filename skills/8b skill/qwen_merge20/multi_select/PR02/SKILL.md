

```markdown
# Supplier Application Review Policy

## Applicability Rules
### Check A (Entity Identity)
- **Applicable** when `supplier_tier == "premium"` or `settlement_region == "overseas"`.  
- **Evidence**: Reward 1 in R01, R09, R19.  
- **Unresolved**: May apply unconditionally (R02, R18) or depend on other attributes.  

### Check B (Account Ownership)
- **Applicable** when `supplier_tier == "premium"` (R01, R09, R19) or always required (R02, R18).  
- **Evidence**: Reward 1 in R01, R09, R19.  
- **Unresolved**: Conflicting rules between attribute dependency and always-required claims.  

### Check C (Direct Settlement Documents)
- **Applicable** when `settlement_channel == "direct"`.  
- **Evidence**: Reward 1 in R03, R14, R19.  
- **Ruled Out**: Inapplicable for `settlement_channel == "platform"` (R03, R19).  

### Check D (Platform Payment Authorization)
- **Applicable** when `settlement_channel == "platform"`.  
- **Evidence**: Reward 1 in R03, R09, R19.  
- **Ruled Out**: Inapplicable for `settlement_channel == "direct"` (R03, R19).  

### Check E (Data Processing Terms)
- **Applicable** when `data_access == "personal"`.  
- **Evidence**: Reward 1 in R01, R09, R19.  
- **Ruled Out**: Inapplicable for `data_access == "none"` (R03, R19).  

### Check F (Onsite Staff Credentials)
- **Applicable** when `onsite_service == true` and `supplier_tier == "premium"` (R01, R09, R19).  
- **Evidence**: Reward 1 in R01, R09, R19.  
- **Ruled Out**: Inapplicable for `onsite_service == false` (R03, R19).  

---

## Procedure
1. **Determine Applicability**:  
   - Inspect **Check A** if `supplier_tier == "premium"` or `settlement_region == "overseas"`.  
   - Inspect **Check B** if `supplier_tier == "premium"` (or always required, per R02/R18).  
   - Inspect **Check C** if `settlement_channel == "direct"`.  
   - Inspect **Check D** if `settlement_channel == "platform"`.  
   - Inspect **Check E** if `data_access == "personal"`.  
   - Inspect **Check F** if `onsite_service == true` and `supplier_tier == "premium"`.  

2. **Inspect Checks**:  
   - Call `inspect(application_id, check_id)` for applicable checks.  
   - Collect findings and evidence IDs from valid inspections (reward 1).  

3. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  
   - Reserve one call for `submit_report` (final step).  

---

## Unresolved Cases
- **Check A**: Conflicting rules between attribute dependency and always-required claims.  
- **Check B**: Unclear dependency on `supplier_tier` vs. universal applicability.  
- **Check C/D**: Conflicting evidence between name-based and channel-based rules (R03/R08).  
- **Check E**: Uncertainty about applicability for `data_access == "anonymous"`.  
- **Check F**: Uncertainty about applicability for `supplier_tier == "standard"`.  

---

## Resolved Conditions
- **Check C/D**: Explicitly ruled out for `settlement_channel == "direct/platform"` (R03, R19).  
- **Check E**: Explicitly ruled out for `data_access == "none"` (R03, R19).  
- **Check F**: Explicitly ruled out for `onsite_service == false` (R03, R19).  

---

## Notes
- **Conflicts**: When rules conflict (e.g., Check B's attribute dependency vs. always-required claim), the sources do not resolve the discrepancy.  
- **Generalization**: Rules apply to at most two attributes per check, as per policy.  
- **Defective Findings**: Do not invalidate applicability; only affect the decision (`request_changes`).  
- **Tool Budget**: Use 12 calls, including submission. Final call must be `submit_report`.  

``` 

This skill synthesizes all 20 sources into a structured policy, preserving distinct cases, resolving conflicts where possible, and clearly marking unresolved conditions. It provides executable steps for agents while adhering to the observed patterns and exceptions from the historical records.