# Reporting Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical data processing to produce reporting-line detail deliverables requiring `mapped_rows` output

## Possible Strategies
1. Expand account groups to unlock source_rows if missing
2. Ensure dictionary is attached and accounts are indexed before mapping
3. Apply map_lines directly if prerequisites are already satisfied
4. Verify deliverable availability before publication

## Retrieved Lessons
- From *hierarchical-data-processing-workflow*: Sequential processing of nested groups (account → index → map) is critical for data materialization
- From *dependency-r02-r06*: Map_lines requires dictionary_attached and account_index as prerequisites
- From *dependency-r02-r10*: Store expansion may be required to unlock source_rows through account expansion
- From *dependency-r02-r17*: Aggregation steps must never precede line mapping for this deliverable

## Execution Checklist
1. **Verify source_rows availability**  
   - If missing, execute `expand_account` to unlock account group data

2. **Ensure dictionary is attached**  
   - If `dictionary_attached` is missing, apply `load_dictionary`

3. **Index accounts**  
   - Execute `index_accounts` to create account_index (required for mapping)

4. **Apply line mapping**  
   - Run `map_lines` to assign reporting lines to source postings

5. **Confirm deliverable completion**  
   - Check if `mapped_rows` appears in available_outputs

6. **Final publication**  
   - Execute `publish` when deliverable is satisfied and no remaining work units are needed

## Cautions
- Never reapply single-use operations like `expand_account` after account_expanded exists
- Aggregation (`aggregate`) is irrelevant for this deliverable and will void the candidate
- Publication fails if `mapped_rows` is not explicitly available in available_outputs
- Work units are limited - prioritize essential steps (expand → index → map) over redundant checks

Current observations and environment feedback always override this skill.