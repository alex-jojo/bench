# Supplier Application Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate each check against the supplier's profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine applicability and submit a report with findings and decision.

## Possible Strategies
1. Inspect checks based on public attributes and observed outcomes.
2. Use the `inspect` tool to verify applicability and collect findings.
3. Submit a report with findings and decision based on the results.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required regardless of attributes (e.g., data_access = "none", supplier_tier = "standard").
- **Check B (Account Ownership)**: Required when supplier_tier is "standard".
- **Check D (Platform Payment Authorization)**: Required when settlement_channel is "platform".

## Execution Checklist
1. **Check A**: Inspect using `inspect("P1", "A")` to verify entity identity. Evidence: `M1`.
2. **Check B**: Inspect using `inspect("P1", "B")` to verify account ownership. Evidence: `M2`.
3. **Check D**: Inspect using `inspect("P1", "D")` to verify platform payment authorization. Evidence: `M4`.

## Cautions
- Ensure checks are only performed if they depend on at most two attributes.
- Avoid redundant inspections.
- Use provided material_handles for checks.
- If any finding is defective, use `request_changes`; otherwise, use `approve`.

Current observations and environment feedback always override this skill.