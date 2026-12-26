

```markdown
# Supplier Review Applicability Rules

## Applicability Rules

### Check A (Entity Identity)
**Always required**.  
**Condition**: Always applicable regardless of attributes.  
**Finding**: Consistent if applicant name matches credential; mismatch if names differ.

### Check B (Account Ownership)
**Always required**.  
**Condition**: Always applicable regardless of attributes.  
**Finding**: Consistent if account owner entity ID matches applicant's; mismatch if IDs differ.

### Check C (Direct Settlement Documents)
**Required if** `settlement_channel == "direct"`.  
**Condition**: Direct payment channel.  
**Finding**: Consistent if documents are valid; invalid if documents are not valid on application date.

### Check D (Platform Payment Authorization)
**Required if** `settlement_channel == "platform"`.  
**Condition**: Platform payment authorization.  
**Finding**: Consistent if authorization and signature verification are valid; mismatch if authorization fails.

### Check E (Data Processing Terms)
**Required if** `data_access != "none"`.  
**Condition**: Data access is personal or anonymous.  
**Finding**: Consistent if terms (purpose limitation, access control, deletion) are present; defective if terms are missing.

### Check F (Onsite Staff Credentials)
**Required if** `onsite_service == true`.  
**Condition**: Onsite staff presence.  
**Finding**: Consistent if credentials are valid; invalid if credentials are expired or mismatched.

## Procedure
1. **Inspect all applicable checks** based on the above rules.
2. **Submit findings** with evidence IDs and decision:
   - `approve` if all checks are consistent.
   - `request_changes` if any check is defective.
3. **Complete all checks** even if defects are found.

## Unresolved Cases
- **Check D**: Conflicting evidence in R02 (settlement_channel=direct but Check D applied).  
- **Check E**: R03 (data_access=none) and R05 (data_access=anonymous) show inconsistent applicability.  
- **Check F**: R02 (onsite_service=false) and R03 (onsite_service=true) show Check F applied in both scenarios.

## Skill Output
Use the derived rules to determine applicable checks for each supplier application. Inspect each check in any order, submit findings with evidence IDs, and decide based on consistency. Always include all applicable checks, even if defects are found.
```