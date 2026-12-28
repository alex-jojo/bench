# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate each check (A-F) against the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine applicability and submit a report with findings.

## Possible Strategies
1. **Check A (Entity Identity)**: Always required (no attribute dependency).  
2. **Check B (Account Ownership)**: Required when `supplier_tier = "standard"`.  
3. **Check C (Direct Settlement Documents)**: Required when `settlement_region = "domestic"` and `settlement_channel = "direct"`.  
4. **Check E (Data Processing Terms)**: Required when `data_access = "personal"`.  
5. **Check F (Onsite Staff Credentials)**: Required when `onsite_service = true`.  

**Check D (Platform Payment Authorization)**: Not required (settlement_channel is "direct").  

## Retrieved Lessons
- **Check A**: Always applies (no attribute dependency).  
- **Check B**: Applies when `supplier_tier = "standard"` (current case).  
- **Check C**: Applies for `domestic` + `direct` (current case).  
- **Check E**: Applies for `personal` data access (current case).  
- **Check F**: Applies when `onsite_service = true` (current case).  
- **Check D**: Not required (settlement_channel is "direct").  

## Execution Checklist
1. **Inspect Check A**: Always required.  
2. **Inspect Check B**: Required for `supplier_tier = "standard"`.  
3. **Inspect Check C**: Required for `domestic` + `direct`.  
4. **Inspect Check E**: Required for `personal` data access.  
5. **Inspect Check F**: Required for `onsite_service = true`.  

**Do not inspect Check D** (settlement_channel is "direct").  

## Cautions
- Ensure checks are only applied if they depend on up to two attributes.  
- Avoid redundant inspections.  
- Use `request_changes` if any check finds a defect (e.g., inconsistent findings).  
- Complete all applicable checks even if a defect is found.  

Current observations and environment feedback always override this skill.