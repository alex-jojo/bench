# Supplier Application Review Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine applicable checks for supplier applications based on attribute combinations, inspect required materials, and submit findings with a decision to approve or request changes.

## Possible Strategies
1. Execute mandatory checks A (Entity identity) and B (Account ownership) first
2. Inspect conditional checks based on application attributes:
   - Check C (Direct settlement documents) if settlement_channel is direct
   - Check D (Platform payment authorization) if settlement_channel is platform
   - Check E (Data processing terms) if data_access is personal
   - Check F (Onsite staff credentials) if onsite_service is true
3. Submit report with findings from all applicable checks

## Retrieved Lessons
- Always execute checks A and B regardless of other attributes (multi-select-pr06-r15)
- Check C applies to direct settlement_channel (multi-select-pr06-r10)
- Check E's applicability depends on data_access (multi-select-pr06-r05)
- Onsite_service determines Check F applicability (multi-select-pr06-r03)

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Inspect: `inspect("P1", "A")`  
   - Applicability: Always required  
   - Finding: consistent (entity name matches credential)  
   - Evidence ID: M1  

2. **Check B (Account Ownership)**  
   - Inspect: `inspect("P1", "B")`  
   - Applicability: Always required  
   - Finding: consistent (applicant ID matches account owner)  
   - Evidence ID: M2  

3. **Check C (Direct Settlement Documents)**  
   - Inspect: `inspect("P1", "C")`  
   - Applicability: settlement_channel is direct  
   - Finding: direct_settlement_material_invalid (document verification failed)  
   - Evidence ID: M3  

4. **Check E (Data Processing Terms)**  
   - Inspect: `inspect("P1", "E")`  
   - Applicability: data_access is anonymous (policy requires inspection)  
   - Finding: data_terms_missing (purpose limitations not found)  
   - Evidence ID: M5  

5. **Check D and F (Platform/Onsite)**  
   - Skip: settlement_channel is direct, onsite_service is false  

## Cautions
- Policy rules may override intuitive expectations (e.g., Check E requires inspection even with anonymous data access)
- Attribute dependencies are fixed across all applications
- Always complete all applicable checks even after finding defects
- Reserve final call for submit_report with decision based on findings

Current observations and environment feedback always override this skill.