# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on profile attributes (data_access, settlement_channel, settlement_region, onsite_service, supplier_tier).

## Possible Strategies
1. **Check A (Entity Identity)**: Always required.  
2. **Check B (Account Ownership)**: Always required.  
3. **Check D (Platform Payment Authorization)**: Required when `settlement_channel = "platform"`.  
4. **Check E (Data Processing Terms)**: Required when `data_access = "personal"`.  

## Retrieved Lessons
- **Check A**: Always required regardless of attributes (evidence: consistent finding).  
- **Check B**: Always required regardless of attributes (evidence: consistent finding).  
- **Check D**: Required when `settlement_channel = "platform"` (evidence: consistent finding).  
- **Check E**: Required when `data_access = "personal"` (evidence: consistent finding).  

## Execution Checklist
1. **Check A**: Always inspect.  
2. **Check B**: Always inspect.  
3. **Check D**: Inspect if `settlement_channel = "platform"`.  
4. **Check E**: Inspect if `data_access = "personal"`.  

## Cautions
- Do not assume checks are required unless explicitly determined by attributes.  
- Check C and F are not required in this case (settlement_channel = "platform", onsite_service = false).  

Current observations and environment feedback always override this skill.