

# Supplier Application Review Skill

## Application Procedure
1. **Determine Attributes**: Extract values for `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`, and `settlement_region` from the application.
2. **Determine Applicable Checks**:
   - **Check C** if `settlement_channel == "direct"`.
   - **Check D** if `settlement_channel == "platform"`.
   - **Check E** if `data_access != "none"` (i.e., "personal" or "anonymous").
   - **Check F** if `onsite_service == true`.
   - **Check A** and **Check B** are always applicable (no explicit attribute dependency observed).
3. **Inspect Applicable Checks**: Use `inspect(application_id, check_id)` for each applicable check. Record findings and evidence IDs.
4. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use `approve` if all findings are consistent; otherwise, use `request_changes`.

## Conditional Rules
- **Check A (Entity Identity)**  
  - **Applicable always**.  
  - **Finding**: Consistent if applicant name matches credential name.  
  - **Note**: May depend on `supplier_tier` or `settlement_region` (unresolved).

- **Check B (Account Ownership)**  
  - **Applicable always**.  
  - **Finding**: Consistent if applicant entity ID matches account owner entity ID.  
  - **Note**: May depend on `data_access` or `supplier_tier` (unresolved).

- **Check C (Direct Settlement Documents)**  
  - **Applicable if**: `settlement_channel == "direct"`.  
  - **Finding**: Consistent if documents are valid and issuer verified.  
  - **Unresolved**: No evidence for `settlement_channel == "platform"`.

- **Check D (Platform Payment Authorization)**  
  - **Applicable if**: `settlement_channel == "platform"`.  
  - **Finding**: Consistent if authorized entity matches applicant entity.  
  - **Unresolved**: No evidence for `settlement_channel == "direct"`.

- **Check E (Data Processing Terms)**  
  - **Applicable if**: `data_access != "none"` (i.e., "personal" or "anonymous").  
  - **Finding**: Consistent if terms (purpose limitation, access control, deletion) are present.  
  - **Unresolved**: May depend on `supplier_tier` (e.g., "premium") in addition to `data_access`.

- **Check F (Onsite Staff Credentials)**  
  - **Applicable if**: `onsite_service == true`.  
  - **Finding**: Consistent if staff credentials are valid.  
  - **Unresolved**: No evidence for `onsite_service == false`.

## Unresolved Cases
- **Check A and B**: Applicability may depend on attributes not fully observed (e.g., `supplier_tier`, `settlement_region`).
- **Check E**: Potential dependency on `supplier_tier` (e.g., "premium") not confirmed.
- **Check C and D**: Rules for `settlement_channel == "platform"` or "direct" may depend on additional attributes (e.g., `settlement_region`).
- **Check F**: Applicability for `onsite_service == false` not tested.

## Citations
- **Check C and D**: Trajectory R01, R03, R08, R10, R16, R18.  
- **Check E**: Trajectory R01, R08, R10, R12, R18.  
- **Check F**: Trajectory R01, R03, R05, R07, R09, R10, R16, R18.  
- **Check A and B**: Trajectory R01, R03, R05, R06, R09, R10, R16, R18, R20.  

## Notes
- A single example cannot confirm "always" or "never" rules.  
- Material defects (e.g., Check C's invalid documents) do not affect applicability but impact the report decision.  
- Repeated inspections or zero rewards do not definitively rule out applicability unless tied to a specific attribute.  
- The policy applies consistently across all applications, independent of IDs or material quality.