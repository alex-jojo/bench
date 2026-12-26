# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review using attribute-driven check applicability and evidence-based decision making.

## Possible Strategies
1. Map each check (A-F) to its applicable attributes based on the supplier's profile (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
2. Inspect checks in order of priority based on attribute dependencies
3. Compile findings with evidence IDs from inspections
4. Determine final decision based on material consistency
5. Submit complete report within tool budget constraints

## Retrieved Lessons
- **multi-select-pr04-r20**: Attribute-based check applicability determination (e.g., Check F applies when onsite_service = true)
- **multi-select-pr04-r02**: Budget-conscious inspection sequencing (inspect checks with clear attribute dependencies first)
- **multi-select-pr04-r17**: Evidence-based decision making (submit request_changes if any finding is defective)

## Execution Checklist
1. **Determine applicable checks**:
   - **Check A**: Always required (tentatively) based on prior observations
   - **Check D**: Required when settlement_channel = platform
   - **Check F**: Required when onsite_service = true
   - **Check B**: Unlikely applicable for standard tier (based on multi-select-pr04-r20)
   - **Check C**: Not applicable (settlement_channel = platform, settlement_region = domestic)
   - **Check E**: Not applicable (data_access = none)

2. **Inspect applicable checks**:
   - Call `inspect(application_id, "A")`
   - Call `inspect(application_id, "D")`
   - Call `inspect(application_id, "F")`

3. **Compile findings**:
   - Use returned `finding` and `evidence_id` for each check
   - If any finding is defective (e.g., "subject_identity_mismatch", "platform_authorization_invalid", "onsite_qualification_invalid"), prepare to submit `request_changes`

4. **Submit report**:
   - Use `submit_report(application_id, report)` with:
     - `checks` array containing entries for A, D, F with their findings and evidence IDs
     - `decision` = "approve" if all findings are consistent, else "request_changes"

## Cautions
- Do not assume check requirements based on check names alone
- Prioritize checks with clear attribute dependencies first (e.g., Check D and F)
- Ensure evidence IDs match inspection results
- Respect tool call budget constraints (max 12 calls)
- If Check A is found to be inapplicable based on new data, revise the strategy accordingly

Current observations and environment feedback always override this skill.