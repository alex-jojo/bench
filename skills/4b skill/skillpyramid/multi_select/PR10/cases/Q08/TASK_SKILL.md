# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on applicable checks derived from public attributes.

## Possible Strategies
1. Evaluate each check against the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine applicability.
2. Inspect applicable checks using the inspect tool.
3. Compile findings and submit a report with decision.

## Retrieved Lessons
- Check D (platform payment authorization) applies when settlement_channel is platform.
- Check E (data processing terms) applies when data_access is personal.
- Check A (entity identity) applies when supplier_tier is premium.

## Execution Checklist
1. **Check A (Entity Identity)**  
   - **Condition**: supplier_tier == "premium"  
   - **Action**: `inspect("P1", "A")`  
   - **Expected Finding**: "consistent" (based on historical trajectory R07).  

2. **Check D (Platform Payment Authorization)**  
   - **Condition**: settlement_channel == "platform"  
   - **Action**: `inspect("P1", "D")`  
   - **Expected Finding**: "consistent" (based on historical trajectory R07).  

3. **Check E (Data Processing Terms)**  
   - **Condition**: data_access == "personal"  
   - **Action**: `inspect("P1", "E")`  
   - **Expected Finding**: "consistent" (based on historical trajectory R07).  

## Cautions
- Ensure all applicable checks are inspected even if defects are found.  
- Use exact attribute values for evaluation.  
- Uninspected checks (e.g., B, C, F) are not included in the report.  

Current observations and environment feedback always override this skill.