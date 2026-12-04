# Supplier Application Review Check Planner

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)

## Possible Strategies
1. Identify applicable checks using attribute-based rules from historical data
2. Execute inspections for all applicable checks
3. Compile findings and submit report with appropriate decision

## Retrieved Lessons
- Check C (Direct settlement documents) applies when settlement_channel = "direct" (R06, R14)
- Check E (Data processing terms) applies when data_access = "personal" (R06, R05)
- Check F (Onsite staff credentials) applies when onsite_service = true (R04, R05)
- Check A (Entity identity) may apply when settlement_region = "overseas" (R04) or always required (R06)
- Check B (Account ownership) may apply when data_access ≠ "none" (R05) or supplier_tier = "premium" (R06)

## Execution Checklist
1. **Identify public attributes** from application profile:
   - settlement_region: overseas
   - settlement_channel: direct
   - data_access: personal
   - onsite_service: false
   - supplier_tier: standard

2. **Determine applicable checks** based on attribute rules:
   - **Check C**: settlement_channel = direct ✅
   - **Check E**: data_access = personal ✅
   - **Check A**: settlement_region = overseas (R04) ✅
   - **Check B**: data_access = personal (R05) ✅
   - **Check F**: onsite_service = false ❌
   - **Check D**: settlement_channel ≠ platform ❌

3. **Execute inspections** for applicable checks:
   - inspect("P1", "C")
   - inspect("P1", "E")
   - inspect("P1", "A")
   - inspect("P1", "B")

4. **Compile findings** from inspections:
   - For each check, record finding and evidence_id from inspection results

5. **Submit report**:
   - If any finding is defective (e.g., "subject_identity_mismatch", "data_terms_missing"), use decision = "request_changes"
   - If all findings are "consistent", use decision = "approve"

## Cautions
- Check A and B applicability rules are partially unresolved (R04 vs R06)
- Check B may require additional validation for data_access = "personal" (R05)
- Always verify findings from inspections before submitting report
- Ensure all applicable checks are inspected before submission

Current observations and environment feedback always override this skill.