# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attributes and submitting findings for review. Ensure all checks dependent on up to two attributes are inspected and findings are compiled into a report.

## Possible Strategies
1. Map attributes to applicable checks using the supplier-check-applicability-rules.
2. Inspect each applicable check to determine findings.
3. Compile findings and submit a report with decision based on findings.

## Retrieved Lessons
- Check A (Entity identity) is always required.
- Check B (Account ownership) is required when supplier_tier is standard.
- Check D (Platform payment authorization) is required when settlement_channel is platform.
- Check E (Data processing terms) is required when data_access is not none.

## Execution Checklist
1. **Inspect Check A**: Verify applicant's name matches credential. Use `inspect("P1", "A")`.
2. **Inspect Check B**: Compare account owner's entity ID with applicant's. Use `inspect("P1", "B")`.
3. **Inspect Check D**: Validate platform payment authorization. Use `inspect("P1", "D")`.
4. **Inspect Check E**: Confirm data processing terms (purpose limitations, access controls, deletion terms). Use `inspect("P1", "E")`.

5. **Compile Findings**: 
   - If all checks return "consistent", submit with decision "approve".
   - If any check returns a defective finding (e.g., "subject_identity_mismatch"), submit with decision "request_changes".

6. **Submit Report**: Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`.

## Cautions
- Ensure checks are only applied if they depend on up to two attributes.
- Verify findings against the application's material and attribute values.
- Complete all applicable checks even if a defect is found.
- Use the provided `action_space` functions exactly as described; do not invent commands.