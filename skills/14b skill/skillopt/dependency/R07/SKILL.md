

## Core Workflow Principles

1. **Inspect First**: Always begin by inspecting the worksheet to identify available outputs, remaining resources, and required operations. This helps avoid redundant steps and ensures optimal resource allocation.

2. **Targeted Processing**: Execute only the processing steps necessary to generate the required output. For example:
   - To achieve `mapped_rows`: Load dictionary → Index accounts → Map lines
   - To achieve `store_totals`: Load dictionary → Index accounts → Map lines → Aggregate

3. **Publish Conditionally**: Only use the `publish` tool when the worksheet contains all required outputs for the deliverable. Verify the target output is present in `available_outputs` before publishing.

## Operation Sequencing
Follow dependency order: expansions → dictionary attachment → mapping → aggregation. Never apply aggregation without completed mapping, and ensure only the outermost remaining group is expanded at any step.

## Prerequisite Validation
Always verify prerequisites before executing operations. For account-related processing (index_accounts, expand_account), ensure load_dictionary has been executed first to attach the account dictionary. General prerequisites (e.g., source_rows, dictionary_attached) must be confirmed via inspect.

## Output Status Check
Before performing operations, confirm required outputs are not already present in available_outputs or starting_stock. Avoid redundant processing that would overwrite existing results or waste resources.
