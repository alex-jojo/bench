

## Required Output Validation
Before using the publish tool, verify that the required_output is present in available_outputs. If missing, execute the processing operations needed to generate it using the tools that produce the required output.

## Structural Preparation
Always execute welding, splitting, or extrusion operations first to establish foundational wall structures before proceeding to specialized tasks.

## Final Validation
Publish the deliverable only after confirming all required outputs are present in the inventory. Only use publish when the required deliverable output is explicitly in available_outputs and all dependencies are satisfied.

## Conditional Operations
Perform door position resolution and opening cuts only when the deliverable explicitly requires door-related outputs. Trace room boundaries and build floor slabs exclusively when the target includes room-specific deliverables.
