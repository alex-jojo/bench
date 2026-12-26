# Source Posting Register Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-processing task to generate source_rows containing period, store, source account, and signed amount fields.

## Possible Strategies
1. Expand required groups (account, store) to unlock source_rows
2. Verify output completeness before publication
3. Optimize for minimal work unit consumption

## Retrieved Lessons
- **dependency-r07-r08** confirms that expanding period, account, and store groups enables source_rows materialization. Since period is already expanded in starting_stock, focus on account and store.
- **dependency-r07-r10** establishes that group expansions must precede mapping operations, though mapping may not be required here.
- **dependency-r07-r06** emphasizes prerequisite steps (dictionary loading, indexing) for mapping, but these may be unnecessary if source_rows is directly available post-expansion.

## Execution Checklist
1. **Inspect** worksheet to confirm missing outputs (account_expanded, store_expanded, source_rows)
2. **Expand_account** if account_expanded is missing (consumes 1 work unit)
3. **Expand_store** if store_expanded is missing (consumes 1 work unit)
4. **Verify** source_rows appears in available_outputs after expansions
5. **Publish** when source_rows meets deliverable requirements (period, store, source account, signed amount)

## Cautions
- Avoid redundant expansions that void candidates (e.g., re-expanding already expanded groups)
- Monitor work_units: only 2 available for processing steps
- Ensure all required fields (period, store, source account, signed amount) are present in final source_rows output
- If source_rows remains missing after expansions, consider alternative paths involving mapping operations (map_lines) with proper prerequisites

Current observations and environment feedback always override this skill.