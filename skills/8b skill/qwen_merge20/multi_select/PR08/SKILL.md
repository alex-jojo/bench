

```markdown
# Supplier Application Review Skill for PR08

## Application Procedure
1. **Inspect All Applicable Checks** based on the following rules:
   - **Check A (Entity Identity)**: Always required. Inspect regardless of attributes.
   - **Check B (Account Ownership)**: Always required. Inspect regardless of attributes.
   - **Check C (Direct Settlement Documents)**: Inspect if `settlement_channel == "direct"`.
   - **Check D (Platform Payment Authorization)**: Inspect if `settlement_channel == "platform"`.
   - **Check E (Data Processing Terms)**: Inspect if `data_access == "personal"` or `data_access == "anonymous"`.
   - **Check F (Onsite Staff Credentials)**: Inspect if `onsite_service == true`.

2. **Submit Report** with findings and evidence IDs from all applicable checks. Use `approve` if all findings are consistent; use `request_changes` if any defective findings are found.

## Conditional Rules
- **Check A**: Always applicable. Inspect regardless of attributes. Finding is "consistent" if applicant name matches credential name.
- **Check B**: Always applicable. Inspect regardless of attributes. Finding is "consistent" if applicant entity ID matches account owner entity ID.
- **Check C**: Applicable only when `settlement_channel == "direct"`. Evidence: Trajectory R01, R02, R03, R05, R08, R10, R12, R16, R18, R19, R20.
- **Check D**: Applicable only when `settlement_channel == "platform"`. Evidence: Trajectory R01, R02, R03, R05, R07, R08, R10, R13, R14, R16, R17, R18, R19, R20.
- **Check E**: Applicable when `data_access == "personal"` or `data_access == "anonymous"`. Evidence: Trajectory R01, R02, R05, R06, R07, R08, R10, R12, R13, R16, R18, R19, R20.
- **Check F**: Applicable only when `onsite_service == true`. Evidence: Trajectory R01, R02, R03, R05, R07, R08, R10, R12, R13, R14, R16, R17, R18, R19, R20.

## Unresolved Cases
- **Check A and B**: While always required, their material validity (e.g., name match, entity ID match) may vary independently of attributes.
- **Check C and D**: No evidence confirms applicability for other settlement channels (e.g., `settlement_region`).
- **Check E**: Could depend on additional attributes (e.g., `supplier_tier`), but no evidence confirms this.
- **Check F**: No evidence confirms dependency on attributes other than `onsite_service`.

## Notes
- A single example (e.g., R01) cannot establish "always" or "never" rules. Material defects (e.g., Check C's invalid documents) do not affect applicability but impact the report decision.
- Repeated inspections or zero rewards do not definitively rule out applicability unless tied to a specific attribute.
- **Defective Findings**: Continue inspecting all applicable checks even if a defect is found. Use `request_changes` if any defective findings are identified.

## Citations
- **Trajectory R01**: Steps 1–7 confirm applicability of A, B, C, D, E, F for the given attributes.
- **Trajectory R02**: Steps 1–6 confirm applicability of A, B, C, D, E, F for the given attributes.
- **Trajectory R03**: Steps 1–4 confirm applicability of A, B, C for the given attributes.
- **Trajectory R04**: Steps 1–4 confirm applicability of A, B, D for the given attributes.
- **Trajectory R05**: Steps 1–6 confirm applicability of A, B, D, E, F for the given attributes.
- **Trajectory R06**: Steps 1–4 confirm applicability of A, B, D, E for the given attributes.
- **Trajectory R07**: Steps 1–4 confirm applicability of A, B, D, E, F for the given attributes.
- **Trajectory R08**: Steps 1–7 confirm applicability of C, D, E, F for the given attributes.
- **Trajectory R09**: Steps 1–5 confirm applicability of D, B, F, A for the given attributes.
- **Trajectory R10**: Steps 1–7 confirm applicability of C, D, E, F for the given attributes.
- **Trajectory R11**: Steps 1–4 confirm applicability of A, B, C for the given attributes.
- **Trajectory R12**: Steps 1–3 confirm applicability of C, E, A for the given attributes.
- **Trajectory R13**: Steps 1–4 confirm applicability of A, B, D, E, F for the given attributes.
- **Trajectory R14**: Steps 1–5 confirm applicability of B, D, C for the given attributes.
- **Trajectory R15**: Steps 1–4 confirm applicability of A, B, D, E for the given attributes.
- **Trajectory R16**: Steps 1–6 confirm applicability of A, B, C, D, E, F for the given attributes.
- **Trajectory R17**: Steps 1–4 confirm applicability of D, A, B for the given attributes.
- **Trajectory R18**: Steps 1–6 confirm applicability of C, F, E, A, B for the given attributes.
- **Trajectory R19**: Steps 1–6 confirm applicability of C, F, E, A, B for the given attributes.
- **Trajectory R20**: Steps 1–12 confirm applicability of A, B, C, D, E, F for the given attributes.

## Final Decision Logic
- **Approve** if all applicable checks have consistent findings.
- **Request Changes** if any applicable check has a defective finding (e.g., mismatched names, invalid documents, missing terms).
```