# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting a decision based on findings.

## Possible Strategies
1. Evaluate the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
2. Apply check applicability rules based on attribute pairs
3. Execute inspections in any order
4. Submit report with findings and decision

## Retrieved Lessons
- Check B (Account Ownership) applies when settlement_region is overseas and data_access is none, or when supplier_tier is premium
- Check C (Direct Settlement Documents) applies when settlement_channel is direct
- Check F (Onsite Staff Credentials) applies when onsite_service is true
- Check A (Entity Identity) is always required
- Check D (Platform Payment Authorization) applies when settlement_channel is platform
- Check E (Data Processing Terms) applies when data_access is personal

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Inspect: `inspect("P1", "A")`  
   - Applicability: Always required  

2. **Check B (Account Ownership)**  
   - Inspect: `inspect("P1", "B")`  
   - Applicability: settlement_region=overseas + data_access=none OR supplier_tier=premium  

3. **Check C (Direct Settlement Documents)**  
   - Inspect: `inspect("P1", "C")`  
   - Applicability: settlement_channel=direct  

4. **Check F (Onsite Staff Credentials)**  
   - Inspect: `inspect("P1", "F")`  
   - Applicability: onsite_service=true  

## Cautions
- Continue inspecting all checks even after finding defects
- Use `request_changes` if any applicable finding is defective
- Verify attribute combinations against historical patterns
- Reserve one call for final submission

Current observations and environment feedback always override this skill.