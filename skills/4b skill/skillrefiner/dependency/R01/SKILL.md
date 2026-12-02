name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Use expand_period, expand_store, and expand_account in sequence when required outputs depend on grouping expansions
- Publish immediately after required outputs (e.g., period_expanded, store_expanded, account_expanded) become available
- Load the account dictionary ('load_dictionary') as a prerequisite for mapping lines ('map_lines') and aggregation ('aggregate') tools
- Sequence 'load_dictionary' before any tool that depends on the attached dictionary (e.g., 'map_lines', 'aggregate')
- Verify all required outputs from prerequisites are present in available_outputs before executing a tool
- Explicitly require 'source_rows' to be present in available_outputs before publication

## Guardrails
- Do not assume 'dictionary_attached' is pre-present; explicitly call 'load_dictionary' when not present
- Do not substitute 'store_totals' or 'mapped_rows' for 'source_rows' when explicitly required
- Do not apply tools without confirming their prerequisites are met

## Acceptance Criteria
Publish when the worksheet meets the requested deliverable and all required outputs (including source_rows) are present.