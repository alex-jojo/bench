

## Deliverable Validation
Before publishing, verify the required output is either: 1) Already present in starting_stock, or 2) Fully generated through necessary processing steps. Explicitly check that the required output appears in the available_outputs list before using the publish tool.

## Core Workflow Principles

1. **Finalize with Publication**: Always conclude with the `publish` action once the required output is achieved and validated.

2. **Direct Tool Mapping**: Use the processing tool that directly produces the required output (e.g., `map_lines` → `mapped_rows`, `aggregate` → `store_totals`).

3. **Avoid Redundancy**: Check available outputs (via `inspect` or starting_stock) to skip unnecessary operations like re-expanding already-opened groups.

4. **Minimalist Execution**: Perform only the processing steps necessary to generate the required output, avoiding extraneous operations that don't contribute to the deliverable.

## Map Tools to Deliverables
Before taking action, cross-reference the `required_output` with the `produces` field of tools. Only use tools that directly contribute to generating the required deliverable.

## Operation Sequencing
Map lines (map_lines) must be completed before aggregation (aggregate) since mapping is a prerequisite for generating store_totals.
