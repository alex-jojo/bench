

```markdown
# Supplier Application Review Skill (PR05)

## Application Procedure
1. **Extract Attributes**: Identify `settlement_channel`, `supplier_tier`, `data_access`, `onsite_service`, and `settlement_region` from the application.
2. **Inspect Checks Based on Rules**:
   - **Check A (Entity Identity)**: Always required. Verify applicant's name matches credential name.
   - **Check B (Account Ownership)**: Required if `supplier_tier == "premium"`.
   - **Check C (Direct Settlement Documents)**: Required if `settlement_channel == "direct"`.
   - **Check D (Platform Payment Authorization)**: Required if `settlement_channel == "platform"`.
   - **Check E (Data Processing Terms)**: Required if `data_access == "personal"`.
   - **Check F (Onsite Staff Credentials)**: Required if `onsite_service == true`.
3. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use `request_changes` if any check has a defective finding; otherwise, use `approve`.

## Conditional Rules
- **Check A**: Always applicable (no attribute dependency observed).  
- **Check B**: Applicable only if `supplier_tier == "premium"` (confirmed in R01, R02, R05).  
- **Check C**: Applicable only if `settlement_channel == "direct"` (confirmed in R02, R03, R08).  
- **Check D**: Applicable only if `settlement_channel == "platform"` (confirmed in R01, R03, R05).  
- **Check E**: Applicable only if `data_access == "personal"` (confirmed in R02, R03, R05).  
- **Check F**: Applicable only if `onsite_service == true` (confirmed in R03, R05, R08).  

## Unresolved Cases
- **Check A**: No evidence of attribute dependency, but policy allows for exceptions (untested).  
- **Check B**: No data for `supplier_tier == "standard"`; could depend on other attributes.  
- **Check C**: No evidence for `settlement_channel == "platform"`; could depend on `settlement_region`.  
- **Check E**: No evidence for `data_access == "anonymous"` or `none`; could depend on `supplier_tier`.  

## Resolved Conflicts
- **Check C vs. D**: Conflicting conditions resolved by `settlement_channel` (direct vs. platform).  
- **Check B vs. A**: No overlap; B depends on tier, A is universal.  
- **Check E vs. F**: Independent rules; E depends on data access, F on onsite service.  

## Output Requirements
- **Report Format**: Include `checks` array with `check_id`, `finding`, and `evidence_id`.  
- **Decision**:  
  - `approve` if all applicable checks pass.  
  - `request_changes` if any check has a defective finding.  
- **Budget**: Reserve one call for `submit_report` (max 12 tool calls).  

## Citations
- **Trajectory R01–R20**: Confirmed rules for A, B, C, D, E, F.  
- **Policy**: Each check depends on at most two attributes (e.g., B: tier; C: channel).  

## Notes
- Rules for untested conditions (e.g., `supplier_tier == "standard"`) require further validation.  
- Defective findings (e.g., "subject_identity_mismatch") do not invalidate check applicability.  
- Always inspect all applicable checks before submission.  
``` 

This skill synthesizes all source rules, resolves conflicts, and preserves unresolved cases while ensuring clarity and executable steps for the agent.