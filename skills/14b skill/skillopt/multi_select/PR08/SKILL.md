

## Check Applicability Rules

| Check | Condition | Notes |
|-------|-----------|-------|
| A | Always applicable | Applicant name vs credential name comparison |
| B | Always applicable | Account owner ID vs applicant ID comparison |
| C | `settlement_channel == 'direct'` | Direct settlement document checks |
| D | `settlement_channel == 'platform'` | Platform payment authorization |
| E | `data_access != 'none'` | Requires purpose limitations, access controls, deletion terms |
| F | `onsite_service == true` | Onsite staff credential verification |

## Report Submission Rules

1. **Inclusion**: Only include checks with reward=1 (applicable) in the report
2. **Exclusion**: Never include checks with reward=0 (inapplicable)
3. **Inspection**: All applicable checks must be inspected before submission
4. **Decision Logic**: Use `approve` if all applicable checks have `consistent` findings; use `request_changes` if any applicable check has a `defective` finding
5. **Completeness**: Complete all applicable checks even after finding defects
