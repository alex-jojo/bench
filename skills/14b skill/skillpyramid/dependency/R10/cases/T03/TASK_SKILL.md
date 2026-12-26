# Reporting-Line Mapping Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Data-processing-mapping task to deliver `mapped_rows` by assigning reporting lines to source accounts, ensuring prerequisites are validated before each operation.  

## Possible Strategies  
1. Validate worksheet state and available resources using `inspect` before executing operations.  
2. Expand account groups to expose `source_rows` if missing.  
3. Apply `map_lines` to assign reporting lines to source postings.  
4. Confirm `mapped_rows` meets deliverable requirements before publishing.  

## Retrieved Lessons  
- **dependency-r10-r10**: `map_lines` requires `source_rows` (generated via `expand_account`) to produce `mapped_rows`.  
- **inspect-and-validate-prerequisites**: Always validate worksheet state and dependencies before executing operations to avoid voiding candidates.  
- **dependency-r10-r08**: Expanding account groups (`expand_account`) is critical to generate `source_rows` for mapping.  

## Execution Checklist  
1. **Validate prerequisites**: Use `inspect` to confirm `source_rows` is not already available and that work units are sufficient for `expand_account` and `map_lines`.  
2. **Expand account groups**: Execute `expand_account` to generate `source_rows` (required for `map_lines`).  
3. **Map reporting lines**: Apply `map_lines` to assign reporting lines to source postings, producing `mapped_rows`.  
4. **Verify deliverable**: Confirm `mapped_rows` is available and matches the required output.  
5. **Publish worksheet**: Execute `publish` only when `mapped_rows` meets deliverable criteria.  

## Cautions  
- Single-use operations like `expand_account` and `map_lines` void candidates if applied twice.  
- Always check work unit availability before executing `map_lines` (costs 1 work unit).  
- Do not assume `source_rows` exists; validate via `inspect` before skipping `expand_account`.  
- Publication must occur only when `mapped_rows` exactly matches `required_output`.  

Current observations and environment feedback always override this skill.