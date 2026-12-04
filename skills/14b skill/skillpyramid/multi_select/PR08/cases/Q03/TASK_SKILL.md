# Supplier Check Application Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply supplier review checks conditionally based on public attributes (settlement_channel, data_access, onsite_service, supplier_tier) with attribute-specific triggers for checks (C/D for settlement_channel, E for data_access, F for onsite_service) and unresolved cases for checks A/B requiring further validation

## Possible Strategies
1. Evaluate settlement_channel: apply check D (platform) when settlement_channel is platform
2. Evaluate data_access: apply check E when data_access is personal
3. Evaluate onsite_service: apply check F when onsite_service is true
4. Apply check B when data_access is personal and supplier_tier is premium
5. Apply check A when supplier_tier is premium
6. Submit report with findings for all applicable checks

## Retrieved Lessons
- conditional-supplier-check-application: Attribute-based check triggers (C/D for settlement_channel, E for data_access, F for onsite_service)
- multi-select-pr08-r18: Report submission protocol with evidence IDs and decision logic
- multi-select-pr08-r07: Policy alignment for check D (platform) and check E (personal data access)

## Execution Checklist
1. **Identify attributes** from application profile:
   - settlement_channel: platform
   - data_access: personal
   - onsite_service: true
   - supplier_tier: premium

2. **Trigger checks based on attributes**:
   - Check D (Platform payment authorization): settlement_channel is platform
   - Check E (Data processing terms): data_access is personal
   - Check F (Onsite staff credentials): onsite_service is true
   - Check B (Account ownership): data_access is personal and supplier_tier is premium
   - Check A (Entity identity): supplier_tier is premium

3. **Inspect checks** using `inspect(application_id, check_id)`:
   - For each applicable check (A, B, D, E, F)
   - Record findings and evidence IDs from observations

4. **Compile findings**:
   - Include all applicable checks with their findings and evidence IDs
   - Use `request_changes` if any finding is defective (e.g., "account_owner_mismatch", "onsite_qualification_invalid")

5. **Submit report** using `submit_report(application_id, report)`:
   - Include all applicable checks with findings and evidence IDs
   - Set decision to "approve" if all findings are consistent, otherwise "request_changes"

## Cautions
- Ensure attribute-check mapping is accurate (e.g., check D only for platform settlement_channel)
- Avoid redundant inspections (e.g., check C is not needed for platform settlement_channel)
- Respect tool call budget (max 12 calls including submission)
- Check A and B may require further validation beyond current attribute conditions
- Unresolved checks (C) should be skipped unless attributes suggest applicability

Current observations and environment feedback always override this skill.