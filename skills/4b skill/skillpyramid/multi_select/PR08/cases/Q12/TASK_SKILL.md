# Supplier Application Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify which supplier review checks (A–F) apply based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Inspect applicable checks and submit a report with findings and decision.

## Possible Strategies
1. Use attribute dependencies to determine applicable checks (A–F)
2. Inspect each applicable check using the inspect tool
3. Aggregate findings and evidence IDs
4. Submit report with decision based on findings

## Retrieved Lessons
- Check applicability determined by attribute dependencies
- Each check is a Boolean function of at most two attributes
- Always inspect all applicable checks regardless of defects
- Check C and D are mutually exclusive based on settlement_channel
- Check E applies only when data_access is not "none"
- Check F applies only when onsite_service is "true"

## Execution Checklist
1. **Determine applicable checks**:
   - Always apply checks A and B
   - Apply check D (Platform payment authorization) because settlement_channel is "platform"
   - Apply check F (Onsite staff credentials) because onsite_service is "true"
   - Do not apply check E (Data processing terms) because data_access is "none"
   - Do not apply check C (Direct settlement documents) because settlement_channel is "platform"

2. **Inspect applicable checks**:
   - Call `inspect("P1", "A")` for Entity identity
   - Call `inspect("P1", "B")` for Account ownership
   - Call `inspect("P1", "D")` for Platform payment authorization
   - Call `inspect("P1", "F")` for Onsite staff credentials

3. **Record findings**:
   - For each check, note finding (e.g., "consistent", "subject_identity_mismatch") and evidence_id

4. **Submit report**:
   - Include all applicable checks with findings and evidence IDs
   - Decide "approve" if all checks are consistent; otherwise, "request_changes"

## Cautions
- Do not assume check requirements based on names
- Use provided reference material for attribute mappings
- Complete all applicable checks even after finding defects
- Inspect defective material to determine applicability
- Always follow the fixed review policy across applications
- Use the exact check_id, finding, and evidence_id from inspect results
- Submit report only after inspecting all applicable checks