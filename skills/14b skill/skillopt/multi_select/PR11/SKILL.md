

## Check Applicability Rules
- **Check A (Entity identity)** applies when comparing applicant name with credential
- **Check B (Account ownership)** applies when comparing entity ID with applicant
- **Check C (Direct settlement documents)** applies when `settlement_channel` is `direct`
- **Check D (Platform payment authorization)** applies when `settlement_channel` is `platform`
- **Check E (Data processing terms)** applies when data_access is `personal` or `anonymous`
- **Check F (Onsite staff credentials)** applies when `onsite_service` is `true`

## Core Review Process
1. Inspect all checks that apply to the current application based on its attributes
2. Collect evidence IDs from successful inspections for inclusion in the report
3. Make the final decision: approve if all applicable checks are consistent, otherwise request changes
4. Always reserve the final tool call for submitting the report

## Decision Logic
Use `request_changes` if any included check (reward=1) has a defective finding. Use `approve` only if all included checks have consistent findings.

## Budget Management
Always reserve one final call for submit_report. Do not exceed 11 inspection calls to ensure submission within 12-call budget.
