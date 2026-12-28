# Supplier Application Review Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which checks apply to the current supplier application based on public attributes and submit a report with findings and decision.

## Possible Strategies
1. Inspect Check A (Entity Identity) always required
2. Inspect Check C (Direct Settlement Documents) when settlement_channel is direct
3. Inspect Check F (Onsite Staff Credentials) when onsite_service is true
4. Inspect other checks (B, D, E) based on attribute combinations

## Retrieved Lessons
- Check A is always required regardless of attributes
- Check C applies when settlement_channel is direct
- Check F applies when onsite_service is true
- Check B may apply for premium-tier suppliers with personal data access
- Check D may apply for overseas settlements via platform channels
- Check E may apply for suppliers with personal data access

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Always required  
   - Use `inspect("P1", "A")`  
   - Expected finding: "consistent"  

2. **Check C (Direct Settlement Documents)**  
   - Required because `settlement_channel = "direct"`  
   - Use `inspect("P1", "C")`  
   - Expected finding: "consistent"  

3. **Check F (Onsite Staff Credentials)**  
   - Not required because `onsite_service = false`  
   - Skip this check  

4. **Check B (Account Ownership)**  
   - May apply for premium-tier suppliers with personal data access  
   - Skip because `supplier_tier = "standard"` and `data_access = "anonymous"`  

5. **Check D (Platform Payment Authorization)**  
   - May apply for overseas settlements via platform channels  
   - Skip because `settlement_channel = "direct"`  

6. **Check E (Data Processing Terms)**  
   - May apply for suppliers with personal data access  
   - Skip because `data_access = "anonymous"`  

## Cautions
- Always complete all applicable checks even if defects are found
- Check A's requirement is not tied to public attributes but is always applied
- Some checks (B, D, E) may apply in different scenarios but are not tested in this trajectory
- Use evidence IDs from successful inspections (e.g., V2 for Check C, V1 for Check A)
- Decision is "approve" if all applicable checks are consistent, otherwise "request_changes"

Current observations and environment feedback always override this skill.