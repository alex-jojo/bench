# Dictionary Attachment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the correct account dictionary to a worksheet through hierarchical grouping and processing steps required for publication.

## Possible Strategies
Follow hierarchical group expansion (period → account → store), index accounts, map lines, load the dictionary, and publish when ready.

## Retrieved Lessons
- **hierarchical-grouping-and-processing-for-publication**: Ensure group expansions (period → account → store) are applied in sequence to materialize required outputs.
- **group-expansion-sequence-for-publication**: Expand groups in the correct order to avoid candidate voiding.
- **dependency-r08-r12**: Validate dictionary availability before loading to prevent candidate voiding.

## Execution Checklist
1. **Expand Period Group**: Use `expand_period` to materialize `period_expanded`.
2. **Expand Account Group**: Use `expand_account` to materialize `account_expanded`.
3. **Expand Store Group**: Use `expand_store` to materialize `store_expanded`.
4. **Load Dictionary**: Use `load_dictionary` to attach the supplied account dictionary, producing `dictionary_attached`.
5. **Publish**: Submit the worksheet for publication once all prerequisites are satisfied.

## Cautions
- **Order Matters**: Group expansions must be applied in the sequence period → account → store to avoid candidate voiding.
- **Dictionary Validation**: Ensure the dictionary is available and correctly aligned before calling `load_dictionary`.
- **Single-Use Processing**: Reapplying operations like `expand_account` or `index_accounts` voids the candidate.
- **Work Unit Management**: Monitor remaining work units and calls to avoid exceeding limits.
- **Publication Requirements**: All deliverables (e.g., `dictionary_attached`) must be validated before submission.

Current observations and environment feedback always override this skill.