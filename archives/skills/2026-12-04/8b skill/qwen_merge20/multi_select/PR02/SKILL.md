

```markdown
# Supplier Application Review Skill

## Application Procedure
1. **Extract Attributes**: Identify `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.
2. **Select Applicable Checks**: Use the conditional rules below to determine which checks apply.
3. **Inspect Checks**: Perform `inspect(application_id, check_id)` for each applicable check in any order. Collect findings and evidence IDs from successful inspections.
4. **Submit Report**: After inspecting all applicable checks, call `submit_report` with the findings. Use `approve` if all findings are consistent; otherwise, use `request_changes`.

## Conditional Rules
- **Check A (Entity Identity)**  
  - **Always required** (no attribute dependency observed).  
  - *Evidence*: Confirmed in multiple trajectories (R01, R02, R05, R12, R13, R14, R16, R17, R18, R20).  

- **Check B (Account Ownership)**  
  - **Required if** `supplier_tier == "premium"`.  
  - *Evidence*: Confirmed in R01, R03, R05, R07, R10, R17.  
  - *Unresolved*: May also depend on `settlement_region` or `data_access` (uncertain).  

- **Check C (Direct Settlement Documents)**  
  - **Required if** `settlement_channel == "direct"`.  
  - *Evidence*: Confirmed in R03, R08, R14, R19, R20.  
  - *Ruled Out*: Inapplicable if `settlement_channel == "platform"` (R03, R08, R14).  

- **Check D (Platform Payment Authorization)**  
  - **Required if** `settlement_channel == "platform"`.  
  - *Evidence*: Confirmed in R03, R04, R07, R12, R18, R20.  
  - *Ruled Out*: Inapplicable if `settlement_channel == "direct"` (R03, R08, R14).  

- **Check E (Data Processing Terms)**  
  - **Required if** `data_access == "personal"`.  
  - *Evidence*: Confirmed in R01, R03, R05, R09, R12, R14, R19, R20.  
  - *Ruled Out*: Inapplicable if `data_access == "anonymous"` or `data_access == "none"` (R04, R05, R07, R12).  

- **Check F (Onsite Staff Credentials)**  
  - **Required if** `onsite_service == true`.  
  - *Evidence*: Confirmed in R01, R03, R04, R05, R07, R08, R12, R14, R16, R17, R18, R20.  
  - *Ruled Out*: Inapplicable if `onsite_service == false` (R02, R03, R08, R14).  

## Unresolved Cases
- **Check A and B**: No attribute dependency confirmed. May require further testing to determine if they are always required or depend on unobserved attributes.  
- **Check C and D**: While `settlement_channel` determines applicability, no evidence confirms dependencies on `settlement_region` or `supplier_tier`.  
- **Check E**: While `data_access == "personal"` triggers applicability, no evidence confirms exclusivity (e.g., `data_access == "anonymous"` may still apply in some cases).  
- **Check F**: While `onsite_service == true` triggers applicability, no evidence confirms exclusivity (e.g., `supplier_tier` may influence it).  

## Notes
- **Defective Findings**: If any applicable check has a defective finding (e.g., "account_owner_mismatch"), use `request_changes`. Continue inspecting all applicable checks even after defects.  
- **Material Validity**: Defective material (e.g., invalid credentials) does not invalidate applicability (e.g., Check F was marked "consistent" despite potential defects).  
- **Policy Constraints**: Rules are Boolean functions of **at most two attributes** (e.g., Check B depends on `supplier_tier`, Check C on `settlement_channel`).  

## Citations
- **Check A**: R01, R02, R05, R12, R13, R14, R16, R17, R18, R20.  
- **Check B**: R01, R03, R05, R07, R10, R17.  
- **Check C**: R03, R08, R14, R19, R20.  
- **Check D**: R03, R04, R07, R12, R18, R20.  
- **Check E**: R01, R03, R05, R09, R12, R14, R19, R20.  
- **Check F**: R01, R03, R04, R05, R07, R08, R12, R14, R16, R17, R18, R20.  
``` 

This skill synthesizes all confirmed rules from the source trajectories while explicitly noting unresolved cases. It prioritizes clarity, executability, and adherence to the fixed policy of using at most two attributes per check.