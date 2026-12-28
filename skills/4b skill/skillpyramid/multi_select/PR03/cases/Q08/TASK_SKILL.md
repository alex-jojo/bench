# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications to determine which review checks (A–F) apply based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Submit a report with findings and evidence IDs for applicable checks.

## Possible Strategies
1. **Check A (Entity Identity)**: Always required when `supplier_tier` is **premium**.  
2. **Check B (Account Ownership)**: Always required when `supplier_tier` is **premium**.  
3. **Check D (Platform Payment Authorization)**: Required when `settlement_channel` is **platform**.  
4. **Check E (Data Processing Terms)**: Required when `data_access` is **personal** or **anonymous**.  

## Retrieved Lessons
- **Check A**: Always applies for premium tiers (observed in trajectory R13).  
- **Check B**: Always applies for premium tiers (observed in trajectory R13).  
- **Check D**: Applies for platform channels (observed in trajectory R17).  
- **Check E**: Applies for personal/anonymous data access (observed in trajectory R08).  

## Execution Checklist
1. **Check A**:  
   - **Action**: `inspect("P1", "A")`  
   - **Check**: `supplier_tier == "premium"`  
   - **Expected**: Consistent (observed in trajectory R13).  

2. **Check B**:  
   - **Action**: `inspect("P1", "B")`  
   - **Check**: `supplier_tier == "premium"`  
   - **Expected**: Consistent (observed in trajectory R13).  

3. **Check D**:  
   - **Action**: `inspect("P1", "D")`  
   - **Check**: `settlement_channel == "platform"`  
   - **Expected**: Consistent (observed in trajectory R17).  

4. **Check E**:  
   - **Action**: `inspect("P1", "E")`  
   - **Check**: `data_access == "personal"`  
   - **Expected**: Consistent (observed in trajectory R08).  

## Cautions
- **Check C (Direct Settlement Documents)**: Not applicable (settlement_channel is "platform").  
- **Check F (Onsite Staff Credentials)**: Not applicable (onsite_service is false).  
- **Uninspected Checks**: Only apply if first valid inspection confirms applicability.  

Current observations and environment feedback always override this skill.