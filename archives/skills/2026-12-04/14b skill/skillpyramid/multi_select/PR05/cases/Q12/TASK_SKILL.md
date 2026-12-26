# Supplier Application Review Attribute Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional-attribute-based review of supplier applications with settlement_region: domestic, settlement_channel: platform, data_access: none, onsite_service: true, supplier_tier: standard

## Possible Strategies
1. Map checks to attributes using retrieved rules
2. Execute inspections for applicable checks
3. Compile findings into structured report
4. Submit final decision based on findings

## Retrieved Lessons
- **supplier-application-review-policy-attribute-based**: Conditional check logic based on attributes
- **multi-select-pr05-r02**: Check B applies to standard tier, Check D applies to platform channel
- **multi-select-pr05-r18**: Check B required when supplier_tier = standard, Check D required when settlement_channel = platform

## Execution Checklist
1. **Identify attributes**:
   - settlement_region: domestic
   - settlement_channel: platform
   - data_access: none
   - onsite_service: true
   - supplier_tier: standard

2. **Determine applicable checks**:
   - **Check B (Account ownership)**: supplier_tier = standard → required
   - **Check D (Platform payment authorization)**: settlement_channel = platform → required
   - **Check F (Onsite staff credentials)**: onsite_service = true → required

3. **Inspect checks**:
   - Call `inspect("P1", "B")` for Check B
   - Call `inspect("P1", "D")` for Check D
   - Call `inspect("P1", "F")` for Check F

4. **Compile findings**:
   - Use returned `finding` and `evidence_id` for each check
   - Include all three checks in report

5. **Submit report**:
   - If all findings are `consistent`, use `approve`
   - If any finding is `defective`, use `request_changes`

## Cautions
- Must not exceed 12 tool calls
- Must complete all applicable checks even with defects
- Must use current application_id="P1" for all calls
- Check B applicability for standard tier is provisional (based on R18)
- Check F applicability for true onsite_service is provisional (based on R03)

Current observations and environment feedback always override this skill.