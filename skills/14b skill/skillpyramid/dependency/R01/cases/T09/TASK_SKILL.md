# Source Row Unlock Strategy  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Unlock structured source_rows output containing period, store, source account, and signed amount for original postings in worksheet data processing tasks.  

## Possible Strategies  
1. Expand account group first to materialize source_rows (proven in dependency-r01-r08)  
2. Verify source_rows contains all required fields before publication  
3. Avoid redundant expansions/mappings that do not contribute to deliverable  

## Retrieved Lessons  
- **dependency-r01-r08**: Expanding account group is critical to unlock source_rows when deliverable requires original postings with account data  
- **dependency-r01-r15**: Map_lines requires source_rows as prerequisite, but this is not needed here since deliverable is source_rows itself  
- **work-order-processing-abstract**: Structured workflow confirms account expansion precedes mapping/aggregation steps  

## Execution Checklist  
1. [Inspect worksheet] Confirm starting_stock contains base_worksheet  
2. [Expand account group] Apply `expand_account` to generate account_expanded (consumes 1 work unit)  
3. [Verify source_rows] Check available_outputs for source_rows containing:  
   - Period data  
   - Store data  
   - Source account codes  
   - Signed amounts  
4. [Publish] Submit via `publish` when all required fields are present in source_rows  

## Cautions  
- Work units are limited (3 total) - avoid unnecessary expansions  
- Do not apply map_lines or aggregate unless deliverable explicitly requires mapped_rows or store_totals  
- Verify field completeness before publication (missing data may cause failed submission)  

Current observations and environment feedback always override this skill.