

## Check Applicability Rules

- **Check A (Entity identity)**: Always applicable
- **Check B (Account ownership)**: Always applicable
- **Check C (Direct settlement documents)**: Applicable if `settlement_channel == "direct"`
- **Check D (Platform payment authorization)**: Applicable if `settlement_channel == "platform"`
- **Check E (Data processing terms)**: Applicable if `data_access == "personal"`
- **Check F (Onsite staff credentials)**: Applicable if `onsite_service == true`

**Report Inclusion Criteria**
- Include checks with reward=1 (applicable) exactly once
- Exclude checks with reward=0 (inapplicable) even if inspected
- Use finding and evidence_id from the same episode

**Decision Logic**
- approve: All applicable checks (reward=1) have finding="consistent"
- request_changes: Any applicable check has finding="defective"
- Complete all applicable checks before submission

**Submission Protocol**
- Reserve final call for submit_report
- Do not submit until all applicable checks are inspected
- Repeated inspections of inapplicable checks consume budget but do not affect report content
