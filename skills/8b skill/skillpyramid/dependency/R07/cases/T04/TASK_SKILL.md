# Store Totals Workflow for Financial Reporting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals grouped by period and reporting line, ensuring all required expansions and mappings are completed before final publication.

## Possible Strategies
1. Expand account, period, and store groups to unlock source data
2. Load account dictionary for mapping accuracy
3. Build batch index to link source accounts to reporting lines
4. Map source postings to reporting lines with period/store context
5. Aggregate mapped data to produce store_totals
6. Validate output completeness before publication

## Retrieved Lessons
- **Group Expansion**: Must expand account, period, and store groups before mapping (dependency-r07-r20)
- **Dictionary Attachment**: Required before indexing (dependency-r07-r06)
- **Sequential Processing**: Index accounts → map lines → aggregate (dependency-r07-r07)
- **Prerequisite Checks**: Always verify expanded groups and dictionary attachment before mapping (dependency-r07-r06)

## Execution Checklist
1. **Expand Groups**  
   - Use `expand_account` to unlock account-level data  
   - Use `expand_period` to unlock period-level data  
   - Use `expand_store` to unlock store-level data  

2. **Load Dictionary**  
   - Execute `load_dictionary` to attach account dictionary  
   *(Critical: Missing dictionary voids candidate per dependency-r07-r06)*  

3. **Build Batch Index**  
   - Run `index_accounts` to create mapping between source accounts and reporting lines  

4. **Map Source Postings**  
   - Execute `map_lines` to assign reporting lines to postings  
   *(Requires expanded groups and dictionary attachment)*  

5. **Aggregate Totals**  
   - Use `aggregate` to produce `store_totals` grouped by period and reporting line  
   *(Consumes 1 work unit; ensure 7+ work units available)*  

6. **Validate Output**  
   - Inspect worksheet to confirm `store_totals` is available  
   - Verify no missing prerequisites (e.g., unexpanded groups)  

7. **Publish Results**  
   - Execute `publish` when worksheet meets deliverable requirements  

## Cautions
- **Order Sensitivity**: Skipping any expansion step voids the candidate (dependency-r07-r06)  
- **Work Unit Limit**: Aggregate consumes 1 unit; ensure 7+ units remain  
- **Prerequisite Checks**: Always inspect before publishing to avoid voiding the candidate  
- **No Parallelism**: Follow sequential dependency chain (expand → load → index → map → aggregate)  

Current observations and environment feedback always override this skill.