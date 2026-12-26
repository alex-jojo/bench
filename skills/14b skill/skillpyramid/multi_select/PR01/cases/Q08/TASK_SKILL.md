# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of the six checks (A-F) apply to the current supplier application based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). Inspect each applicable check, compile findings, and submit a report with decision logic based on material consistency.

## Possible Strategies
Use the following attribute-to-check mappings derived from historical trajectories:
- **Check A (Entity identity)**: Required when `data_access=personal` or `supplier_tier=premium`
- **Check B (Account ownership)**: Required when `supplier_tier=premium`
- **Check D (Platform payment authorization)**: Required when `settlement_channel=platform`
- **Check E (Data processing terms)**: Required when `data_access=personal`
- **Check F (Onsite staff credentials)**: Required when `onsite_service=true` (not applicable here)
- **Check C (Direct settlement documents)**: Required when `settlement_channel=direct` (not applicable here)

## Retrieved Lessons
- **supplier-review-check-applicability-policy**: Provides pattern for determining check applicability based on public attributes
- **multi-select-pr01-r09**: Confirmed that `data_access=personal` triggers Check E and `settlement_channel=platform` triggers Check D
- **multi-select-pr01-r11**: Confirmed that `data_access=personal` triggers Check A and `supplier_tier=premium` triggers Check B
- **multi-select-pr01-r10**: Confirmed that `supplier_tier=premium` triggers Check A and B, and `settlement_channel=platform` triggers Check D

## Execution Checklist
1. **Identify applicable checks**:
   - For current attributes (`data_access=personal`, `settlement_channel=platform`, `supplier_tier=premium`), applicable checks are A, B, D, E
   - Exclude C (settlement_channel=direct) and F (onsite_service=false)

2. **Execute inspections**:
   - Call `inspect("P1", "A")` to verify entity identity
   - Call `inspect("P1", "B")` to verify account ownership
   - Call `inspect("P1", "D")` to verify platform payment authorization
   - Call `inspect("P1", "E")` to verify data processing terms

3. **Compile findings**:
   - Collect `finding` and `evidence_id` from each inspection
   - Ensure only checks with `reward=1` (applicable) are included in the report

4. **Decision logic**:
   - Use `approve` if all applicable checks have `finding=consistent`
   - Use `request_changes` if any applicable check has a defective finding (e.g., `subject_identity_mismatch`, `platform_authorization_invalid`, etc.)

5. **Submit report**:
   - Use `submit_report("P1", report)` with findings and decision
   - Reserve one call for submission (ensure ≤11 inspections)

## Cautions
- Do not assume check applicability based on check names alone (e.g., `data_access=personal` does not automatically trigger Check B)
- Must use actual inspection results to determine findings (e.g., Check A may require name verification even if attributes suggest applicability)
- Respect tool call budget limits (max 12 calls, reserve one for submission)
- `onsite_service=false` eliminates need for Check F
- Single trajectories (e.g., R11) may not confirm universal rules; always validate against current application data

Current observations and environment feedback always override this skill.