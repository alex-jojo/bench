# Supplier Review Check Applicability Based on Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications to determine which review checks (A–F) are applicable based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. Map each check (A–F) to its relevant attributes.
2. Validate applicability based on current attribute values.
3. Inspect applicable checks using the `inspect` tool.
4. Submit a report with findings and evidence IDs.

## Retrieved Lessons
- **Check D (Platform Payment Authorization)**: Applicable when `settlement_channel = "platform"` (current value: "platform"). 
- **Check E (Data Processing Terms)**: Applicable when `data_access = "personal"` (current value: "personal").

## Execution Checklist
1. **Check D**: Inspect platform payment authorization. Verify authorizing entity and signature verification. 
   - If consistent, finding: "consistent".
   - If defective, finding: "platform_authorization_invalid".
2. **Check E**: Inspect data processing terms. Confirm presence of purpose limitations, access controls, and deletion terms.
   - If consistent, finding: "consistent".
   - If defective, finding: "data_terms_missing".

## Cautions
- Only inspect checks based on the five public attributes.
- Ensure checks are evaluated against the exact attributes and not assumptions beyond the five defined.
- If any check is defective, submit `request_changes`.