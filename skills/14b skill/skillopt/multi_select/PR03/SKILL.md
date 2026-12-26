

## Check Applicability Rules

- **Check A (Entity identity)** is always required (no conditions). Must be inspected.
- **Check B (Account ownership)** is always required (no conditions). Must be inspected.
- **Check C (Direct settlement documents)** applies when `settlement_channel == "direct"` AND `data_access != "none"`.
- **Check D (Platform payment authorization)** applies when `settlement_channel == "platform"`.
- **Check E (Data processing terms)** applies when `data_access != "none"`.
- **Check F (Onsite staff credentials)** applies when `onsite_service == true`.

**Report Inclusion Rules**

- Include **only** checks that are applicable (reward 1). Exclude checks with reward 0 (inapplicable).
- Inspect **all applicable checks** even if a defect is found.
- Submit **all applicable checks** exactly once in the report with their finding and evidence_id.

**Decision Rules**

- Use `approve` **only if** all applicable checks have `finding == "consistent"`.
- Use `request_changes` if **any** applicable check has a defective finding (e.g., `data_terms_missing`, `account_owner_mismatch`).

**Error Prevention**

- Do not include checks with reward 0 in the report (e.g., Check D in R18, Check F in R09).
- Ensure all applicable checks are inspected and included (e.g., Check C in R06, Check B in R19).
- Always use `request_changes` when applicable checks have defective findings (e.g., R19's Check B).
