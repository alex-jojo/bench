# Supplier Application Review Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the current supplier application and submit a report based on applicable checks, ensuring all relevant checks are inspected and findings are documented.

## Possible Strategies
1. Identify applicable checks based on the supplier's attributes.
2. Inspect each applicable check using the `inspect` tool.
3. Compile findings and submit a report with the correct decision.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required. Found a subject identity mismatch in the trajectory.
- **Check B (Account Ownership)**: Required when `supplier_tier` is "standard". Found consistent results.
- **Check D (Platform Payment Authorization)**: Required when `settlement_channel` is "platform". Found consistent results.
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service` is "true". Found consistent results.

## Execution Checklist
1. **Inspect Check A**: Verify entity identity mismatch (finding: "subject_identity_mismatch", evidence_id: "M1").
2. **Inspect Check B**: Confirm account ownership consistency (finding: "consistent", evidence_id: "M2").
3. **Inspect Check D**: Validate platform payment authorization (finding: "consistent", evidence_id: "M4").
4. **Inspect Check F**: Confirm onsite staff credentials (finding: "consistent", evidence_id: "M6").

## Cautions
- Ensure all checks are inspected even if defects are found.
- Verify findings align with the supplier's attributes and reference material.
- Use `request_changes` if any finding is defective; otherwise, approve.

Current observations and environment feedback always override this skill.