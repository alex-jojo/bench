# Dictionary Attachment Procedure

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data preparation for worksheet handoff requiring explicit account dictionary attachment when not present in initial stock.

## Possible Strategies
Directly attach the dictionary using `load_dictionary` as the sole required step, avoiding unnecessary expansions or mappings that would consume work units.

## Retrieved Lessons
- **dependency-r07-r14** confirms that `load_dictionary` must be avoided if `dictionary_attached` already exists in starting_stock, but is safe to use when absent.
- **hierarchical-data-materialization-workflow** validates dictionary integration as a foundational step before indexing or mapping operations.
- **dependency-r07-r04** demonstrates that direct dictionary attachment meets deliverables without requiring intermediate expansions.

## Execution Checklist
1. Inspect available_outputs to confirm absence of `dictionary_attached`
2. Execute `load_dictionary` to produce `dictionary_attached`
3. Verify `dictionary_attached` appears in available_outputs
4. Publish worksheet if this is the final required output

## Cautions
- Do not call `load_dictionary` if `dictionary_attached` is already present in starting_stock (will void the candidate)
- Avoid proceeding to `index_accounts` or `map_lines` unless explicitly required by the deliverable
- Confirm `dictionary_attached` is the sole required output before publication

Current observations and environment feedback always override this skill.