# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application checks based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit a report with findings and decision.

## Possible Strategies
1. Identify checks dependent on at most two attributes.  
2. Inspect applicable checks in any order.  
3. Submit report with findings and decision based on inspection results.  

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required (no attribute dependency).  
- **Check B (Account Ownership)**: Always required (no attribute dependency).  
- **Check D (Platform Payment Authorization)**: Applies when `settlement_channel = "platform"`.  
- **Check E (Data Processing Terms)**: Applies when `data_access = "personal"`.  
- **Check F (Onsite Staff Credentials)**: Applies when `onsite_service = true`.  
- **Check C (Direct Settlement Documents)**: Applies when `settlement_channel = "direct"` (untested in this case).  

## Execution Checklist
1. **Inspect Check A**: Always required. Verify entity identity consistency.  
2. **Inspect Check B**: Always required. Verify account ownership consistency.  
3. **Inspect Check D**: Required when `settlement_channel = "platform"`. Verify platform authorization.  
4. **Inspect Check E**: Required when `data_access = "personal"`. Verify data processing terms.  
5. **Inspect Check F**: Required when `onsite_service = true`. Verify onsite credentials (not applicable here).  
6. **Submit Report**: Include findings from all applicable checks. Use `approve` if all consistent, `request_changes` if defects found.  

## Cautions
- Always inspect all applicable checks even if defects are found.  
- Check applicability depends on public attributes, not just names.  
- Unresolved checks (e.g., Check C) require further evidence.  
- Submit report with exact findings and evidence IDs from inspections.  

Current observations and environment feedback always override this skill.