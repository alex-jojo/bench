# Supplier Application Review Policy  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Supplier application review and approval based on settlement, data access, and tier attributes.  

## Possible Strategies  
1. Use the inspect tool to evaluate all six checks (A-F) against the application's attributes  
2. Map each check to its relevant attributes based on description  
3. Submit report with findings and decision based on material consistency  

## Retrieved Lessons  
- **multi-select-pr08-r15**: Settlement_region, data_access, and supplier_tier attributes are critical for determining check applicability  
- **multi-select-pr08-r06**: Direct settlement documents (check C) and data processing terms (check E) are commonly required for premium tiers  
- **multi-select-pr08-r14**: Anonymous data access (current application) may affect data processing terms (check E) requirements  

## Execution Checklist  
1. **Call inspect(application_id, "C")** - Direct settlement documents (settlement_channel is direct)  
2. **Call inspect(application_id, "E")** - Data processing terms (data_access is anonymous)  
3. **Call inspect(application_id, "B")** - Account ownership (unclear dependency; inspect to confirm)  
4. **Call inspect(application_id, "A")** - Entity identity (supplier_tier is premium; inspect to confirm)  
5. **Call inspect(application_id, "D")** - Platform payment authorization (settlement_channel is direct; likely inapplicable)  
6. **Call inspect(application_id, "F")** - Onsite staff credentials (onsite_service is false; likely inapplicable)  
7. **Compile findings and evidence** from all checks  
8. **Submit report**:  
   - Use `approve` if all applicable findings are consistent  
   - Use `request_changes` if any applicable finding is defective  

## Cautions  
1. Always inspect all checks even if material defects are found  
2. Limited to 12 tool calls - prioritize critical checks first (C, E, B, A)  
3. Do not assume check applicability based on attribute names alone  
4. Data processing terms (check E) may be required for anonymous data access  
5. Onsite staff credentials (check F) may not apply when onsite_service is false  

Current observations and environment feedback always override this skill.