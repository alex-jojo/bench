# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine applicable checks for supplier applications based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit findings using the inspect and submit_report tools.

## Possible Strategies
1. Use attribute-based rules from retrieved skills to identify applicable checks.
2. Inspect each applicable check using the inspect tool.
3. Compile findings into a report and submit with approve or request_changes decision.

## Retrieved Lessons
- **multi-select-pr04-r10**: Check F is required when onsite_service is true. Check E is required when data_access is not "none". Check D is required when settlement_channel is "platform".
- **multi-select-pr04-r18**: Check F is triggered by onsite_service=true. Check D is triggered by settlement_channel=platform.
- **multi-select-pr04-r13**: Check E is triggered by data_access=anonymous. Check A and B may be conditionally required based on data_access and supplier_tier.

## Execution Checklist
1. **Identify applicable checks** using attribute-based rules:
   - Check A: Likely applicable when data_access is "anonymous" (from r10).
   - Check B: Applicable when data_access is "anonymous" and supplier_tier is "standard" (from r10).
   - Check D: Required when settlement_channel is "platform" (confirmed in r18).
   - Check E: Required when data_access is "anonymous" (from r10).
   - Check F: Required when onsite_service is true (from r18).

2. **Inspect each applicable check** using the inspect tool:
   - For each check (A, B, D, E, F), call inspect(application_id, check_id) to get findings and evidence_id.

3. **Compile findings** into a report:
   - Include all applicable checks with their findings and evidence_id from inspections.
   - Use decision "approve" if all findings are consistent; "request_changes" if any finding is defective.

4. **Submit report** using submit_report(application_id, report) with the compiled checks and decision.

## Cautions
- Avoid assuming check applicability without attribute correlation (e.g., Check A/B may require additional validation).
- Use inspect results for findings, not just attribute logic.
- Respect the 12-call budget (inspect 5 checks + submit = 6 calls).
- Document unresolved cases (e.g., Check A/B dependencies) in the report if applicable.

Current observations and environment feedback always override this skill.