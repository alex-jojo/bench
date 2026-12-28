# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the supplier's attributes and material evidence.

## Possible Strategies
Evaluate each check (A-F) against the supplier's attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine applicability. Use the retrieved skills to infer which checks are required based on public attributes.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required (multi-select-pr01-r10).
- **Check B (Account Ownership)**: Required when supplier_tier is "premium" (multi-select-pr01-r10).
- **Check D (Platform Payment Authorization)**: Applicable when settlement_channel is "platform" (multi-select-pr01-r13).
- **Check E (Data Processing Terms)**: Required when data_access is "personal" (multi-select-pr01-r03).
- **Check F (Onsite Staff Credentials)**: Required when onsite_service is true (multi-select-pr01-r10).

## Execution Checklist
1. **Check A**: Always required. Inspect and verify entity identity.
2. **Check B**: Required for premium-tier suppliers. Inspect account ownership.
3. **Check D**: Applicable for platform settlements. Inspect platform payment authorization.
4. **Check E**: Required for personal data access. Inspect data processing terms.
5. **Check F**: Required for onsite services. Inspect onsite staff credentials.

## Cautions
- Check C (Direct Settlement Documents) is not applicable as settlement_channel is "platform".
- Ensure all checks are inspected even if defects are found. Complete the report with findings and evidence IDs.
- Use the provided application ID and submit the report with the correct decision based on findings.