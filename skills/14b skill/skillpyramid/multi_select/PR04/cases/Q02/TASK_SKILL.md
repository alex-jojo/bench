# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on predefined checks and attributes.

## Possible Strategies
1. Identify applicable checks based on supplier profile attributes
2. Execute inspect calls for each applicable check
3. Compile findings and evidence from inspections
4. Submit final report with decision (approve/request_changes)

## Retrieved Lessons
- **multi-select-pr04-r20**: Keywords match settlement_region, data_access, and supplier_tier attributes
- **multi-select-pr04-r18**: Mentions checks for data access and settlement attributes
- **multi-select-pr04-r12**: Check B (Account ownership) appears to apply when supplier_tier is premium
- **multi-select-pr04-r13**: Check E (Data processing terms) applies when data_access is personal or anonymous
- **multi-select-pr04-r11**: Check B may apply when data_access is none and supplier_tier is premium

## Execution Checklist
1. **Identify applicable checks**:
   - **Check A (Entity identity)**: Always required (based on R20 observation)
   - **Check B (Account ownership)**: Required when supplier_tier is premium
   - **Check C (Direct settlement documents)**: Required when settlement_channel is direct AND settlement_region is overseas
   - **Check D (Platform payment authorization)**: Required when settlement_channel is platform
   - **Check E (Data processing terms)**: Required when data_access is not none
   - **Check F (Onsite staff credentials)**: Required when onsite_service is true

2. **Execute inspections**:
   - Use `inspect(application_id, check_id)` for each applicable check
   - Record findings and evidence IDs from each inspection

3. **Submit report**:
   - Include all applicable checks with their findings and evidence IDs
   - Use `submit_report(application_id, report)` with:
     - `decision`: "approve" if all findings are consistent, "request_changes" if any finding is defective

## Cautions
- Do not assume check applicability based solely on check names
- Ensure all inspections are completed within the 12-call budget
- Correctly map findings to their corresponding evidence IDs
- Check A (Entity identity) may always be required but lacks clear attribute dependency
- Check B (Account ownership) may have unresolved dependencies beyond supplier_tier

Current observations and environment feedback always override this skill.