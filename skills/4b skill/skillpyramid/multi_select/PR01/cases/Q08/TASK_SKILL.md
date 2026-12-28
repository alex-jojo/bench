# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by inspecting applicable checks based on public attributes and submit a report with findings and decision.

## Possible Strategies
1. Inspect checks based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. Apply checks that depend on at most two attributes as per retrieved rules.
3. Submit a report with findings and decision after inspecting all applicable checks.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required regardless of attributes (multi-select-pr01-r10, multi-select-pr01-r01).
- **Check B (Account Ownership)**: Required when supplier_tier is "premium" (multi-select-pr01-r10, multi-select-pr01-r13).
- **Check E (Data Processing Terms)**: Required when data_access is "personal" (multi-select-pr01-r10, multi-select-pr01-r01).
- **Check C (Direct Settlement Documents)**: Not required when settlement_channel is "platform" (multi-select-pr01-r10, multi-select-pr01-r01).
- **Check F (Onsite Staff Credentials)**: Not required when onsite_service is "false" (multi-select-pr01-r10, multi-select-pr01-r13).
- **Check D (Platform Payment Authorization)**: Not tested in current context, but may depend on settlement_channel and settlement_region (multi-select-pr01-r14, multi-select-pr01-r08).

## Execution Checklist
1. **Check A**: Always inspect.  
   - **Action**: `inspect("P1", "A")`  
   - **Check**: Entity identity consistency.  

2. **Check B**: Inspect if supplier_tier is "premium".  
   - **Action**: `inspect("P1", "B")`  
   - **Check**: Account ownership consistency.  

3. **Check E**: Inspect if data_access is "personal".  
   - **Action**: `inspect("P1", "E")`  
   - **Check**: Data processing terms consistency.  

4. **Check C**: Skip if settlement_channel is "platform".  
   - **Action**: Do not inspect.  

5. **Check D**: Skip if settlement_channel is "platform".  
   - **Action**: Do not inspect.  

6. **Check F**: Skip if onsite_service is "false".  
   - **Action**: Do not inspect.  

## Cautions
- **Check D and F**: Not required in current context but may apply in other scenarios.  
- **Check A**: Always required, but no explicit attribute dependency.  
- **Check B and E**: Dependent on specific attributes (supplier_tier, data_access).  
- **Material validity**: Ensure all inspected checks are consistent.  

Current observations and environment feedback always override this skill.