# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using attribute-based check applicability logic and submit findings with appropriate decisions based on inspection results.

## Possible Strategies
1. Use attribute-based logic to identify applicable checks (data_access, settlement_channel, settlement_region, supplier_tier, onsite_service)
2. Execute inspections for each applicable check
3. Compile findings and evidence from inspections
4. Make final approval decision based on findings

## Retrieved Lessons
- **multi-select-pr04-r19**: Check E is required when data_access is not "none" (confirmed by anonymous access)
- **multi-select-pr04-r20**: Check C is required when settlement_channel is "direct" (confirmed by direct settlement)
- **multi-select-pr04-r07**: Check D is only applicable when settlement_channel is "platform" (not needed here)
- **multi-select-pr04-r13**: Check B may be required when supplier_tier is "premium" (current tier is premium)
- **multi-select-pr04-r11**: Check A is always required (no attribute dependency confirmed)

## Execution Checklist
1. **Identify applicable checks** based on public attributes:
   - Check A: Always required (entity identity)
   - Check B: Required when supplier_tier is "premium"
   - Check C: Required when settlement_channel is "direct"
   - Check D: Not required (settlement_channel is "direct")
   - Check E: Required when data_access is not "none" (anonymous access)
   - Check F: Not required (onsite_service is false)

2. **Execute inspections** for applicable checks (A, B, C, E):
   - Call `inspect("P1", "A")` for entity identity
   - Call `inspect("P1", "B")` for account ownership
   - Call `inspect("P1", "C")` for direct settlement documents
   - Call `inspect("P1", "E")` for data processing terms

3. **Compile findings** from inspections:
   - Use returned `finding` and `evidence_id` for each check
   - Record findings in report checks array

4. **Submit report**:
   - If all findings are "consistent", decision = "approve"
   - If any finding is defective (e.g., "data_terms_missing"), decision = "request_changes"
   - Call `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`

## Cautions
- Must strictly follow the 12-call budget limit
- Must not assume material validity - inspect first before decision
- Must use exact check IDs and finding enums from tool definitions
- Check B's applicability for premium tier requires validation
- Check A's unconditional requirement needs confirmation in other trajectories

Current observations and environment feedback always override this skill.