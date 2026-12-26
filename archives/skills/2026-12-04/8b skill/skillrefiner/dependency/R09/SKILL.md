workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Expand Groups Conditionally**: Apply expand_* tools only when the deliverable explicitly requires the expanded group output (store_expanded/period_expanded/account_expanded). Validate completion via inspection before publication.
2. **Mandatory Dictionary Load**: 'load_dictionary' must precede 'map_lines', which must precede 'aggregate' for store_totals. Verify 'dictionary_attached' exists before executing map_lines or publish.
3. **Avoid Unnecessary Expansions**: Do not expand period/account groups unless explicitly required by the deliverable. Reapplying single-use operations or skipping prerequisites causes candidate_void errors.
4. **Prerequisite Checks**: Explicitly confirm 'dictionary_attached' and 'source_rows' existence before critical steps. Assume no automatic availability of outputs.