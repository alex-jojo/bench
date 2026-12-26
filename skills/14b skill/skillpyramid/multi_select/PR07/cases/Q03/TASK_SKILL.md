# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on fixed organizational policy using profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)

## Possible Strategies
1. Map checks to attributes using observed patterns from historical data
2. Execute inspections for applicable checks
3. Compile findings and evidence IDs
4. Make approval decision based on findings

## Retrieved Lessons
- Check C applies when settlement_channel == "direct"
- Check F applies when onsite_service == true
- Check E applies when data_access == "personal"
- Check D applies when settlement_channel == "platform"
- Check B applicability remains unresolved but was applied in historical data
- Check A applicability remains unresolved

## Execution Checklist
1. **Check D (Platform payment authorization)**: 
   - Apply when settlement_channel == "platform"
   - Call `inspect("P1", "D")`

2. **Check E (Data processing terms)**: 
   - Apply when data_access == "personal"
   - Call `inspect("P1", "E")`

3. **Check F (Onsite staff credentials)**: 
   - Apply when onsite_service == true
   - Call `inspect("P1", "F")`

4. **Check B (Account ownership)**: 
   - Apply based on historical precedent (even without clear attribute conditions)
   - Call `inspect("P1", "B")`

5. **Check A (Entity identity)**: 
   - Skip due to unresolved applicability conditions

6. **Check C (Direct settlement documents)**: 
   - Skip as settlement_channel == "platform" not "direct"

7. **Compile findings** from inspections
8. **Submit report** with:
   - All applicable checks (D, E, F, B)
   - Findings and evidence IDs from inspections
   - Decision: approve if all findings are consistent, else request_changes

## Cautions
- Do not assume check applicability based on check name alone
- Must use inspect tool to determine material validity even if check is applicable
- Must complete all applicable checks even if defects are found
- Check B and A applicability remains partially unresolved and may require additional data

Current observations and environment feedback always override this skill.