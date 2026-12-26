

## Critical Output Validation
Before using the `publish` tool, **explicitly verify** that the required_output is present in `available_outputs` by cross-referencing the tool's `produces` field with the current inventory. Do not assume outputs are available based on partial processing.

## Required Processing Checklist
Identify the minimal set of processing steps required to generate the `required_output` by tracing dependencies from the target artifact back through the `produces` fields of tools. Execute only these steps before submission.

## Critical Output Generation Rule
Always execute the tool that directly produces the required_output field from the work order before attempting to publish. For example:
- If required_output is `floor_slabs`, use `build_floor_slabs`
- If required_output is `door_positions`, use `resolve_door_positions`
- If required_output is `complete_model`, ensure all component outputs are generated

## Resource Management
- Prioritize actions that consume fewer work_units
- Reserve final calls for publication
- Avoid actions that would void the candidate
