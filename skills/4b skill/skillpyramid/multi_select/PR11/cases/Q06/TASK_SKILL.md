# Supplier Check Applicability and Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review a supplier application using attribute-based check applicability rules and submit a report with findings and decision.

## Possible Strategies
1. Map attributes to checks using predefined rules.
2. Inspect applicable checks in any order.
3. Submit report with findings and decision based on inspection results.

## Retrieved Lessons
- **supplier-check-applicability-rules**: Maps attributes to checks (A-F) based on 5 public attributes.
- **inspect**: Validates check applicability and material consistency.
- **submit_report**: Compiles findings into a structured report.

## Execution Checklist
1. **Determine applicable checks**:
   - Check A (Entity identity): Always required.
   - Check B (Account ownership): Required when supplier_tier is standard.
   - Check D (Platform payment authorization): Required when settlement_channel is platform.
   - Check E (Data processing terms): Not required (data_access is none).
   - Check F (Onsite staff credentials): Not required (onsite_service is false).
   - Check C (Direct settlement documents): Not required (settlement_channel is platform).

2. **Inspect applicable checks**:
   - Call `inspect("P1", "A")` to verify entity identity.
   - Call `inspect("P1", "B")` to validate account ownership.
   - Call `inspect("P1", "D")` to confirm platform payment authorization.

3. **Compile findings**:
   - Use `finding` and `evidence_id` from each inspect result.
   - If any finding is "defective", use `request_changes`; otherwise, use `approve`.

4. **Submit report**:
   - Include all applicable checks (A, B, D) with findings and evidence IDs.
   - Decision: `approve` or `request_changes` based on findings.

## Cautions
- Inspect all applicable checks even if defects are found.
- Use exact check IDs (A-F) and findings (consistent/defective) from inspect results.
- Ensure no check is included if it should not apply based on attributes.
- Submit report only after all checks are inspected.
- Current observations override any predefined logic.