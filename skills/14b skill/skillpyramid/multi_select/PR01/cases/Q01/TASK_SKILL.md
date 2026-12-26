# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which checks (A-F) apply to the current supplier application based on public attributes and inspection findings, then submit a review report.

## Possible Strategies
1. Use the inspect function for each check (A-F) to determine applicability and collect findings
2. Map check applicability to public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
3. Submit report with all applicable checks and decision based on findings

## Retrieved Lessons
- supplier-review-check-applicability-policy: Each check is a Boolean function of up to two public attributes
- multi-select-pr01-r19: For data_access=anonymous and settlement_channel=platform, check D (platform authorization) applies; check B (account ownership) applies when data_access != personal
- multi-select-pr01-r02: Check A (entity identity) and B (account ownership) are always required; check D applies when settlement_channel=platform
- multi-select-pr01-r04: Check F (onsite credentials) applies when onsite_service=true
- multi-select-pr01-r09: Check D applies when settlement_channel=platform; check F applies when onsite_service=true

## Execution Checklist
1. **Identify applicable checks** based on public attributes:
   - **Check A**: Always required (no attribute dependency)
   - **Check B**: Required when `data_access != "personal"` (current: `data_access = "anonymous"`)
   - **Check D**: Required when `settlement_channel = "platform"` (current: `platform`)
   - **Check F**: Required when `onsite_service = true` (current: `true`)
   - **Check C**: Required when `settlement_channel = "direct"` (current: `platform` → not applicable)
   - **Check E**: Required when `data_access = "personal"` (current: `anonymous` → not applicable)

2. **Inspect each applicable check** using `inspect(application_id, check_id)`:
   - **Check A**: Entity identity (always required)
   - **Check B**: Account ownership (data_access != personal)
   - **Check D**: Platform payment authorization (settlement_channel = platform)
   - **Check F**: Onsite staff credentials (onsite_service = true)

3. **Collect findings and evidence IDs** from each inspection.

4. **Evaluate findings**:
   - If any finding is defective (e.g., "subject_identity_mismatch", "platform_authorization_invalid", etc.), set decision to "request_changes".
   - If all findings are "consistent", set decision to "approve".

5. **Submit report** using `submit_report(application_id, report)` with:
   - All applicable checks (A, B, D, F) included once with their findings and evidence IDs
   - Decision field set to "approve" or "request_changes" based on findings

## Cautions
- Do not assume check applicability based on check name alone; must evaluate based on attributes and inspection results
- Must evaluate all checks even if a defect is found
- Use the current application_id for all inspections
- Ensure report includes exactly one entry per applicable check
- If `data_access = "personal"` or `settlement_channel = "direct"`, inspect additional checks (E/C) accordingly

Current observations and environment feedback always override this skill.