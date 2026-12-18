# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by applying conditional checks based on attributes while reusing mandatory entity verification operations. Determine applicable checks (A-F) using the five public attributes and submit findings with evidence IDs.

## Possible Strategies
1. Execute mandatory entity checks (A and B) first as required by multiple retrieved skills
2. Inspect conditional checks based on attribute values:
   - Check D (Platform Payment Authorization) when settlement_channel is "platform"
   - Check E (Data Processing Terms) when data_access is "personal" or "anonymous"
   - Check F (Onsite Staff Credentials) when onsite_service is "true"
3. Aggregate findings from all applicable checks
4. Submit report with findings and evidence IDs

## Retrieved Lessons
- From multi-select-pr07-r07: Always execute checks A and B first for entity verification
- From multi-select-pr07-r14: Conditional checks depend on at most two attributes
- From multi-select-pr07-r05: Check D is required for platform settlements
- From multi-select-pr07-r13: Conditional checks must follow mandatory validations

## Execution Checklist
1. **Mandatory Checks** (Always required):
   - Inspect A: Entity identity - Compare applicant's name with credential
   - Inspect B: Account ownership - Compare entity ID with account owner

2. **Conditional Checks** (Based on attributes):
   - Since settlement_channel is "platform" → Inspect D: Platform payment authorization
   - Since data_access is "none" → No check E required
   - Since onsite_service is false → No check F required
   - Since supplier_tier is standard → No additional checks required

3. **Report Submission**:
   - Use `submit_report` with all applicable checks
   - If any check has defective finding → Use `request_changes`
   - If all checks are consistent → Use `approve`

## Cautions
- Mandatory checks (A/B) must precede conditional evaluations
- Check D is required for platform settlements regardless of data_access
- Data_access "none" does not require check E
- Onsite_service false eliminates need for check F
- Always verify findings from inspect calls before submission

Current observations and environment feedback always override this skill.