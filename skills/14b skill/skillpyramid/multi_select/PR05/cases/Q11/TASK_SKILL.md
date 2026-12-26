# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review using attribute-based check applicability rules

## Possible Strategies
1. Identify applicable checks using attribute-based rules from retrieved skills
2. Execute inspections in parallel for all applicable checks
3. Compile findings and evidence IDs from inspections
4. Submit final report with approval decision based on findings

## Retrieved Lessons
- **multi-select-pr05-r11**: Confirmed rules for Check C (direct settlement), Check E (personal data), and Check F (onsite service)
- **multi-select-pr05-r15**: Established Check B dependency on supplier_tier (standard) and Check A applicability for anonymous data access
- **multi-select-pr05-r19**: Validated Check A as always required and Check B as conditional on tier/data access
- **multi-select-pr05-r02**: Confirmed Check C applies for direct settlement and Check E for personal data access

## Execution Checklist
1. **Identify public attributes**:
   - settlement_region: overseas
   - settlement_channel: direct
   - data_access: anonymous
   - onsite_service: false
   - supplier_tier: standard

2. **Select applicable checks**:
   - **Check A**: Always required (entity identity verification)
   - **Check B**: Required when supplier_tier = standard (account ownership)
   - **Check C**: Required when settlement_channel = direct (direct settlement documents)
   - **Check D**: Not applicable (platform channel not used)
   - **Check E**: Not applicable (data_access = anonymous)
   - **Check F**: Not applicable (onsite_service = false)

3. **Execute inspections**:
   - Call `inspect("P1", "A")` for entity identity
   - Call `inspect("P1", "B")` for account ownership
   - Call `inspect("P1", "C")` for direct settlement documents

4. **Compile findings**:
   - Use returned `finding` and `evidence_id` from each inspection
   - If any finding is defective (e.g., "subject_identity_mismatch"), set decision to "request_changes"

5. **Submit report**:
   - Include only applicable checks (A, B, C)
   - Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`

## Cautions
- Do not assume check applicability based on check names alone
- Always verify against the organization's fixed policy
- Never inspect checks not confirmed by attribute-based rules
- Material validity does not override applicability rules
- If any applicable check has a defective finding, submit "request_changes" even if other checks are consistent

Current observations and environment feedback always override this skill.