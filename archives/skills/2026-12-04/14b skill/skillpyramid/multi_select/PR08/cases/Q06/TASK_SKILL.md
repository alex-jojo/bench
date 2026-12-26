# Supplier Application Review Policy Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply supplier review checks conditionally based on public attributes (settlement_channel, data_access, onsite_service, supplier_tier) with attribute-specific triggers for checks (C/D for settlement_channel, E for data_access, F for onsite_service) and unresolved cases for checks A/B requiring further validation.

## Possible Strategies
1. Identify applicable checks based on the current application's attributes
2. Execute inspect calls for each applicable check
3. Compile findings and evidence IDs from inspections
4. Submit final report with decision based on findings

## Retrieved Lessons
- **conditional-supplier-check-application**: Attribute-based check triggers (C/D for settlement_channel, E for data_access, F for onsite_service)
- **multi-select-pr08-r10**: Check D applies when settlement_channel is platform, Check A/B may be always required
- **multi-select-pr08-r19**: Check A/B applicability unresolved but always inspected, Check D untested in some trajectories

## Execution Checklist
1. **Identify applicable checks** based on attributes:
   - Check D (Platform payment authorization) when `settlement_channel == "platform"`
   - Check A (Entity identity) and Check B (Account ownership) are always inspected
   - Check C (Direct settlement documents) when `settlement_channel == "direct"`
   - Check E (Data processing terms) when `data_access != "none"`
   - Check F (Onsite staff credentials) when `onsite_service == true`

2. **Execute inspect calls** for each applicable check:
   - Use `inspect(application_id, check_id)` for each applicable check
   - Collect findings and evidence IDs from successful inspections

3. **Submit report** with findings:
   - Include only applicable checks (those with reward=1 or defective material)
   - Decision: `approve` if all applicable checks have "consistent" findings; `request_changes` if any finding is defective

## Cautions
- Check A and B may be always required but their applicability is not fully resolved by current data
- Check D is required when settlement_channel is platform (confirmed in R10)
- Check E is not required when data_access is "none" (current application)
- Check F is not required when onsite_service is false (current application)
- Always maintain separate records for unresolved checks A/B until their conditions are confirmed

Current observations and environment feedback always override this skill.