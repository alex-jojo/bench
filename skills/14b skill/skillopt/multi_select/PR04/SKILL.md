

## Check Applicability Rules

Each check applies based on specific attributes:
- **Check A**: Always required (entity identity verification)
- **Check B**: Always required (account ownership verification)
- **Check C**: Required if `settlement_channel` is `direct`
- **Check D**: Required if `settlement_channel` is `platform`
- **Check E**: Required if `data_access` is `personal` or `anonymous`
- **Check F**: Required if `onsite_service` is `true`

## Inspection Prioritization

1. Evaluate attributes from the application profile first
2. Use the above rules to determine which checks are applicable
3. Inspect only applicable checks, skipping those not governed by current attributes
4. Never inspect checks that are explicitly not applicable based on attribute values

## Decision Logic
Use request_changes if any applicable check (reward=1) has a defective finding (e.g., account_owner_mismatch, onsite_qualification_invalid). Include all applicable checks in the report, even if some findings are defective. Exclude only checks that were never inspected.

## Submission Protocol
Reserve the final call for submit_report. Only submit after inspecting all applicable checks and compiling their findings. Incomplete check coverage will result in zero report credit.
