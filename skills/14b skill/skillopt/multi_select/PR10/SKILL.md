

## Check Applicability Rules

Each check applies based on these conditions:
- **A**: Always required
- **B**: Always required
- **C**: Required if settlement_channel is direct
- **D**: Required if settlement_channel is platform
- **E**: Required if data_access is not 'none'
- **F**: Required if onsite_service is true

## Decision Logic
Use `request_changes` if any applicable check (reward=1) has a defective finding. Use `approve` only when all applicable checks are consistent. Always complete all checks before submission.

## Report Construction Guidelines
- Use the `checks` array in the report only for checks with reward=1 from this episode
- Include the exact `finding` and `evidence_id` from the inspection result
- Never include checks with reward=0 or uninspected checks

## Budget Management
Reserve the final call for `submit_report` regardless of remaining calls. Do not submit until all checks are inspected and processed.
