# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on settlement attributes, data access, and service requirements

## Possible Strategies
1. Identify checks based on application attributes using observed patterns
2. Execute inspections for each applicable check
3. Compile findings with evidence IDs
4. Submit report with approve/request_changes decision

## Retrieved Lessons
- From multi-select-pr03-r15: 
  - Check C is always required when settlement_channel is direct
  - Check E is always required when data_access is personal
  - Check F is required when onsite_service is true
- From multi-select-pr03-r18:
  - Check A and B may be required when data_access is personal
- From multi-select-pr03-r19:
  - Check B may require both data_access: personal and supplier_tier: premium

## Execution Checklist
1. **Check C (Direct settlement documents)**:
   - Required when settlement_channel == "direct"
   - Call inspect(P1, C)

2. **Check E (Data processing terms)**:
   - Required when data_access == "personal"
   - Call inspect(P1, E)

3. **Check F (Onsite staff credentials)**:
   - Required when onsite_service == true
   - Current value is false, skip this check

4. **Check A (Entity identity)**:
   - Observed as applicable when data_access is personal
   - Call inspect(P1, A)

5. **Check B (Account ownership)**:
   - Observed as applicable when data_access is personal
   - Call inspect(P1, B)

6. **Check D (Platform payment authorization)**:
   - Not required when settlement_channel is direct
   - Skip this check

## Cautions
- Do not assume check applicability based solely on check names
- Verify all checks against current attributes
- Ensure evidence IDs are correctly associated with findings
- When multiple rules conflict, prioritize the most specific observed pattern
- Always complete all applicable checks before submitting

Current observations and environment feedback always override this skill.