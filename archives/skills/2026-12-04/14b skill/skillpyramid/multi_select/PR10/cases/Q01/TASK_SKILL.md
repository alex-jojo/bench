# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on predefined rules using public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine applicable checks and make approval/changes decisions.

## Possible Strategies
1. Identify applicable checks based on current application attributes:
   - Check A: Entity identity (applicable if data_access ≠ "none")
   - Check B: Account ownership (always required per R10/R16)
   - Check C: Direct settlement documents (applicable if settlement_channel = "direct")
   - Check D: Platform payment authorization (applicable if settlement_channel = "platform")
   - Check E: Data processing terms (applicable if data_access = "personal")
   - Check F: Onsite staff credentials (applicable if onsite_service = true)

2. Execute inspect calls for each applicable check using application_id "P1"
3. Compile findings and evidence from inspections
4. Submit final report with approve or request_changes based on material consistency

## Retrieved Lessons
- **supplier-application-review-process**: High-level pattern for conditional supplier application review based on public attributes
- **multi-select-pr10-r10**: Check A applies when data_access ≠ "none", Check B is required for premium tier but observed for standard, Check D applies for platform, Check F applies for onsite_service
- **multi-select-pr10-r16**: Check A applies when data_access ≠ "none", Check B appears always required, Check D applies for platform, Check F applies for onsite_service
- **multi-select-pr10-r13**: Check A applies when names match, Check B applies when entity IDs match, Check E applies when data_access = "personal"
- **multi-select-pr10-r05**: Check F applies when onsite_service = true, Check D applies when settlement_channel = "platform", Check A and B appear always required
- **multi-select-pr10-r12**: Check A applies when data_access ≠ "none", Check B applies when entity IDs match, Check E applies when data_access = "personal"

## Execution Checklist
1. **Identify applicable checks** based on current profile:
   - data_access: "anonymous" → Check A applies
   - onsite_service: true → Check F applies
   - settlement_channel: "platform" → Check D applies
   - supplier_tier: "standard" → Check B applies (per R10/R16)
2. **Execute inspect calls** for each applicable check (A, B, D, F) using application_id "P1"
3. **Compile findings** from inspections, including evidence_ids
4. **Submit report** with:
   - All applicable checks (A, B, D, F) with their findings and evidence_ids
   - Decision: "approve" if all findings are "consistent", else "request_changes"

## Cautions
- Must strictly adhere to the 12-call budget limit (4 inspect calls + 1 submit_report = 5 calls used)
- Must use current application_id "P1" for all calls
- Must not include checks not applicable based on current profile (C and E are not applicable here)
- Must ensure each check is included exactly once in the report
- Must use findings and evidence_ids from successful inspections in this episode
- Must reserve one call for final submission

Current observations and environment feedback always override this skill.