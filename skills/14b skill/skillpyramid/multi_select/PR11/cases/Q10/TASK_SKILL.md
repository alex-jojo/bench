# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using a fixed policy based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit a compliance report.

## Possible Strategies
1. Map each check (A-F) to its required attributes using the fixed organizational policy
2. For each check, determine if it applies based on the application's public attributes
3. Execute inspections for applicable checks using the inspect function
4. Compile findings into a structured report with submit_report

## Retrieved Lessons
- The supplier-review-policy-based-on-public-attributes skill establishes that each check is a Boolean function of up to two public attributes
- Provisional skills like multi-select-pr11-r10 and multi-select-pr11-r12 indicate checks for data_access (personal), settlement_region (domestic), settlement_channel (direct), and onsite_service (true) are likely applicable
- The multi-select-pr11-r12 skill suggests standard tier applications require specific data processing terms verification

## Execution Checklist
1. Use inspect function for each applicable check identified by public attributes
   - Check C (Direct settlement documents) applies to direct settlement_channel and domestic settlement_region
   - Check E (Data processing terms) applies to personal data_access
   - Check F (Onsite staff credentials) applies to onsite_service=true
   - Check A (Entity identity) applies to domestic settlement_region (provisional)
   - Check B (Account ownership) applies to personal data_access (provisional)
2. Collect findings and evidence IDs from each inspection
3. Submit report with:
   - All applicable checks (A, B, C, E, F)
   - Findings from inspections
   - Decision: approve if all findings are consistent, request_changes if any finding is defective

## Cautions
- Never assume check applicability based on check name alone
- Must use actual inspection results to determine findings
- Ensure all applicable checks are inspected even if defects are found
- Respect tool call budget limits (max 12 calls)

Current observations and environment feedback always override this skill.