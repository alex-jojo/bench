# Year-End Adjustment Aggregation Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Data aggregation with group expansion for financial worksheet closure, producing store_totals with period-store-reporting line granularity while preserving year-end adjustment entries  

## Possible Strategies  
1. Verify existing expansions (account/period/store) from starting_stock  
2. Map source_rows to reporting lines if not already completed  
3. Aggregate using period, store, and reporting line as grouping keys  
4. Publish results when store_totals meets deliverable requirements  

## Retrieved Lessons  
- From dependency-r09-r06: Mapping lines to reporting categories is prerequisite for accurate aggregation  
- From group-expansion-data-processing-workflow: Aggregation requires mapped_rows as input  
- From dependency-r09-r07: Optimal workflow prioritizes mapping before aggregation to minimize calls  

## Execution Checklist  
1. [Inspect] Verify available_outputs contains source_rows and required expansions  
2. If dictionary_attached is missing:  
   - [Load Dictionary] Use load_dictionary to attach the account dictionary (required for mapping)  
3. If mapped_rows is missing:  
   - [Map Lines] Use map_lines to assign reporting lines to source_rows  
4. [Aggregate] Use aggregate tool with grouping keys: period, store, reporting_line  
5. [Publish] Submit via publish tool when store_totals meets deliverable requirements  

## Cautions  
- Do not reuse operations already performed by supplier (check via inspect)  
- Preserve original year-end adjustment entries during aggregation  
- Work units are limited to 4 - prioritize essential operations (load_dictionary, map_lines, aggregate, publish)  
- Aggregation requires mapped_rows as input (verify via available_outputs)  

Current observations and environment feedback always override this skill.