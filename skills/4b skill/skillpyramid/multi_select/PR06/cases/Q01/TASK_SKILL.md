# Supplier Review Applicability and Reporting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application attributes to determine applicable checks (A-F) and submit findings with a decision (approve/request_changes).

## Possible Strategies
1. Apply checks based on public attributes:  
   - **Check A**: Always required.  
   - **Check B**: Always required.  
   - **Check D**: Required when `settlement_channel = "platform"`.  
   - **Check E**: Required when `data_access = "anonymous"`.  
   - **Check F**: Required when `onsite_service = true`.  
   - **Check C**: Not required when `settlement_channel = "platform"`.  

2. Inspect all applicable checks, then submit findings.

## Retrieved Lessons
- **Check A**: Always required (no attribute dependency).  
- **Check B**: Always required (no attribute dependency).  
- **Check D**: Required for `platform` channel.  
- **Check E**: Required for `anonymous` data access.  
- **Check F**: Required for `true` onsite service.  

## Execution Checklist
1. **Check A**: Inspect entity identity (always required).  
2. **Check B**: Inspect account ownership (always required).  
3. **Check D**: Inspect platform payment authorization (channel = "platform").  
4. **Check E**: Inspect data processing terms (data_access = "anonymous").  
5. **Check F**: Inspect onsite staff credentials (onsite_service = true).  

## Cautions
- Only inspect checks explicitly tied to public attributes.  
- If any check finds a defect (e.g., mismatched entity IDs), use `request_changes`.  
- Complete all applicable checks even if a defect is found.  

Current observations and environment feedback always override this skill.