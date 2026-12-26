# Reporting Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structured data processing to deliver original postings with reporting lines assigned, preserving year-end adjustment entries with equal signed amounts.

## Possible Strategies
Leverage pre-indexed accounts and expanded groups to map source postings to reporting lines with minimal processing calls. Prioritize reusing available outputs (account_expanded, account_index, dictionary_attached) and only expand missing groups (store, period) if source_rows are unavailable.

## Retrieved Lessons
- **dependency-r12-r06** confirms that when account_index and dictionary_attached are already present, the core sequence is: validate source_rows availability → apply map_lines → publish. 
- **structured-data-processing-workflow** emphasizes prerequisite validation and tool sequencing, including expanding groups if required to unlock source data.
- **dependency-r12-r20** highlights that expanding store/period groups may be necessary to generate source_rows if they are not already available.

## Execution Checklist
1. **Verify source_rows availability** via `inspect` (check `available_outputs`). If missing:
   - Apply `expand_store` (1 call, 1 work unit)
   - Apply `expand_period` (1 call, 1 work unit)
2. **Apply map_lines** (1 call, 1 work unit) to assign reporting lines to postings, producing `mapped_rows`
3. **Confirm deliverable requirements**:
   - `mapped_rows` is present in `available_outputs`
   - Year-end adjustment entries are preserved with equal signed amounts
4. **Publish** using `publish` (0 work units, 0 calls)

## Cautions
- Ensure `work_units >= 3` before attempting expansions and mapping (each step consumes 1 work unit)
- Avoid redundant expansions of already available groups (e.g., `account_expanded` is already in starting_stock)
- If `source_rows` remain unavailable after expansions, consider inspecting for missing prerequisites or alternative data sources
- Maintain year-end adjustment integrity by ensuring signed amounts are preserved during mapping

Current observations and environment feedback always override this skill.