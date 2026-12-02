

## Completion Validation
Before publishing, confirm:
1. Required output is in `available_outputs`
2. No irreversible failures occurred
3. All necessary processing steps were completed

### Implementation
- Use `inspect` to verify final state
- Only publish when the worksheet meets the exact deliverable requirements

## Redundant Operations
Avoid applying tools that produce outputs already present in starting_stock or available_outputs. This prevents unnecessary processing steps and resource consumption.

Expand the required groups (account, period, store) to unlock further processing steps

## Tool Selection
Match the required deliverable to the appropriate tool:

| Required Output | Tool to Use |
|----------------|------------|
| store_totals   | aggregate   |
| mapped_rows    | map_lines   |
| source_rows    | inspect     |

### Implementation
- Use the tool that directly produces the required output
- Check if required_output exists in `available_outputs`; if missing, apply the corresponding tool
- Avoid using tools that generate outputs already present in starting_stock or available_outputs
