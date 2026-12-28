# Supplier Application Review Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the current profile attributes (data access: anonymous, settlement channel: direct, settlement region: overseas, supplier tier: standard).

## Possible Strategies
1. **Evaluate each check** (A-F) against the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine applicability.
2. **Apply checks** based on fixed rules derived from reference material:
   - **Check A**: Always required.
   - **Check B**: Always required.
   - **Check C**: Required when settlement_region is overseas and settlement_channel is direct.
   - **Check E**: Required when data_access is anonymous and supplier_tier is standard.
   - **Checks D and F**: Never required.

## Retrieved Lessons
- **Check A**: Always required (entity identity verification).
- **Check B**: Always required (account ownership verification).
- **Check C**: Required when settlement_region is overseas and settlement_channel is direct.
- **Check E**: Required when data_access is anonymous and supplier_tier is standard.
- **Checks D and F**: Never required (platform payment authorization and onsite staff credentials are not applicable in this case).

## Execution Checklist
1. **Inspect Check A** (Entity Identity): Verify applicant's name matches the credential.
2. **Inspect Check B** (Account Ownership): Verify account owner's entity ID matches the applicant's.
3. **Inspect Check C** (Direct Settlement Documents): Check document number, issuer verification, and validity (since settlement_region is overseas and settlement_channel is direct).
4. **Inspect Check E** (Data Processing Terms): Ensure purpose limitations, access controls, and deletion terms are present (data_access is anonymous and supplier_tier is standard).
5. **Submit Report**: Include findings and evidence IDs for applicable checks (A, B, C, E). Use `request_changes` if any finding is defective, otherwise `approve`.

## Cautions
- **Do not assume** checks are required based on attribute names alone. Verify conditions explicitly.
- **Check C** may be required in this case due to settlement_region and settlement_channel matching the conditions outlined in the reference material.
- **Check D and F** are not required based on the current attributes (settlement_channel is direct, onsite_service is false).
- **Always follow the fixed policy** and inspect all applicable checks, even if a defect is found.