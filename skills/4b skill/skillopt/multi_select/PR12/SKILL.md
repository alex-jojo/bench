

### Rule: All applicable checks must be included in the report.

**Conditions**: A check is applicable if its Boolean function of at most two attributes is satisfied.
**Effect**: Include the check in the report with its finding and evidence ID.
**Precedence**: Must be inspected and included regardless of findings.

### Rule: Decision based on findings.

**Conditions**: All applicable checks must be inspected.
**Effect**: If all applicable checks have consistent findings, decision is `approve`. If any check has inconsistent findings, decision is `request_changes`.
**Precedence**: Overrides incomplete reports with partial findings.

### Check A: Entity identity
- **Always applicable**
- **Requires**: applicant_name == credential_name
- **Excludes**: applicant_name != credential_name

### Check B: Account ownership
- **Always applicable**
- **Requires**: applicant_entity_id == account_owner_entity_id
- **Excludes**: applicant_entity_id != account_owner_entity_id
