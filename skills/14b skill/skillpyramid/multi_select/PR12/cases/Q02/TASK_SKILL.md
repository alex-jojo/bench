# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which checks (A-F) are applicable for a supplier application based on public attributes and submit a review report.

## Possible Strategies
1. **Attribute Mapping**: Use settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier to determine applicable checks.
2. **Conditional Rules**: 
   - Check C applies if `settlement_channel == "direct"`
   - Check E applies if `data_access != "none"`
   - Check A/B may apply for premium-tier suppliers (based on R09)
   - Check F applies if `onsite_service == true`
3. **Execution**: Inspect each applicable check, collect findings, and submit report.

## Retrieved Lessons
- **supplier-application-check-applicability-rules**: Framework for attribute-based check selection.
- **multi-select-pr12-r09**: Check C applies for direct settlement channels, Check E for non-none data access.
- **multi-select-pr12-r01**: Premium-tier suppliers may require Check A/B.
- **multi-select-pr12-r14**: Check A/B/E apply when data_access is personal; Check C applies for direct settlement.

## Execution Checklist
1. **Identify Applicable Checks**:
   - Check C: `settlement_channel == "direct"` → Applicable (current value: direct)
   - Check E: `data_access != "none"` → Applicable (current value: anonymous)
   - Check A/B: `supplier_tier == "premium"` → Tentatively applicable (based on R09)
   - Check F: `onsite_service == true` → Not applicable (current value: false)

2. **Inspect Applicable Checks**:
   - Call `inspect("P1", "C")` for Check C
   - Call `inspect("P1", "E")` for Check E
   - Call `inspect("P1", "A")` for Check A
   - Call `inspect("P1", "B")` for Check B

3. **Submit Report**:
   - Compile findings and evidence IDs from inspections
   - Use `submit_report("P1", {checks: [...], decision: "approve" || "request_changes"})`
   - Decision: `approve` if all findings are consistent; `request_changes` if any defective findings (e.g., `subject_identity_mismatch`, `data_terms_missing`)

## Cautions
- **Attribute Dependencies**: Some checks (A/B) have unresolved dependencies on premium-tier suppliers; inspect even if rules are tentative.
- **Budget Constraints**: Limit inspections to confirmed applicable checks to avoid exhausting the 12-call budget.
- **Defective Material**: Continue inspecting all applicable checks even if a defective finding is detected.
- **Evidence IDs**: Use exact evidence IDs returned by `inspect` calls in the report.

Current observations and environment feedback always override this skill.