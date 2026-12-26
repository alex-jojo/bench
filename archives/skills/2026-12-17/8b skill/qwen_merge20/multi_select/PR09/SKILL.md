

# Supplier Application Review Skill (PR09)

## Application Procedure
1. **Inspect Required Checks** based on the following rules:
   - Always inspect **Check A** and **Check B** (entity identity and account ownership)
   - Inspect **Check E** if `data_access == "personal"`
   - Inspect **Check F** if `onsite_service == true`
   - Inspect **Check C** if `settlement_channel == "direct"`
   - Inspect **Check D** if `settlement_channel == "platform"`

2. **Submit Report** with:
   - All applicable checks (each exactly once)
   - Findings and evidence IDs from inspections
   - Decision: `approve` if all findings are consistent, `request_changes` if any finding is defective

3. **Complete all applicable checks** even after finding defects

## Conditional Rules

### Check A (Entity Identity)
- **Applicable Always**
- **Finding**: "consistent" if applicant name matches credential name
- **Evidence ID**: Always recorded
- **Unresolved**: May depend on `supplier_tier` or `settlement_region` in other cases

### Check B (Account Ownership)
- **Applicable Always**
- **Finding**: "account_owner_mismatch" if entity IDs don't match
- **Evidence ID**: Always recorded
- **Unresolved**: May depend on `supplier_tier` or `settlement_region` in other cases

### Check C (Direct Settlement Documents)
- **Applicable if** `settlement_channel == "direct"`
- **Finding**: "consistent" if documents are valid (certificate number, issuer verification, validity on application date)
- **Evidence ID**: Recorded only if applicable
- **Unresolved**: Could depend on `settlement_region` or `supplier_tier`

### Check D (Platform Payment Authorization)
- **Applicable if** `settlement_channel == "platform"`
- **Finding**: "consistent" if authorizing entity and signature verification are valid
- **Evidence ID**: Recorded only if applicable
- **Unresolved**: Could depend on `settlement_region` or `data_access`

### Check E (Data Processing Terms)
- **Applicable if** `data_access == "personal"`
- **Finding**: "consistent" if purpose limitations, access controls, and deletion terms are present
- **Evidence ID**: Recorded only if applicable
- **Unresolved**: Could depend on `supplier_tier` or `onsite_service`

### Check F (Onsite Staff Credentials)
- **Applicable if** `onsite_service == true`
- **Finding**: "consistent" if staff credentials and employer are valid
- **Evidence ID**: Recorded only if applicable
- **Unresolved**: Could depend on `supplier_tier` or `settlement_region`

## Unresolved Cases
- **Check C**: Confirmed to depend on `settlement_channel == "direct"` (R01, R02, R09)
- **Check D**: Confirmed to depend on `settlement_channel == "platform"` (R02, R08, R14)
- **Check E**: Confirmed to depend on `data_access == "personal"` (R01, R02, R09)
- **Check F**: Confirmed to depend on `onsite_service == true` (R03, R09, R14)
- **Check A/B**: No attribute dependency confirmed (R01, R02, R09, R14), but may depend on other attributes in other cases

## Key Observations
- **Always Required**: Checks A and B are always applicable regardless of attributes
- **Conditional Checks**: C, D, E, F depend on specific attribute values
- **Defective Material**: Does not invalidate applicability but may trigger `request_changes`
- **Policy**: Checks are independent and read-only; submit_report ends the episode

## Example Workflow
1. Inspect Check A (always required)
2. Inspect Check B (always required)
3. If `data_access == "personal"`, inspect Check E
4. If `onsite_service == true`, inspect Check F
5. If `settlement_channel == "direct"`, inspect Check C
6. If `settlement_channel == "platform"`, inspect Check D
7. Submit report with findings and decision

## Notes
- A single example cannot establish universal rules
- Material validity affects findings, not applicability
- Policy is fixed across all applications
- Unresolved cases require further testing with additional trajectories