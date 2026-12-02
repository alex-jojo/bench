

## Process intermediate components first
Always complete all necessary intermediate processing steps (e.g., wall extrusion, room tracing, door positioning) before final deliverable creation. This ensures required inputs are available for subsequent operations.

## Pre-Publish Validation
Before using the `publish` tool, explicitly verify that all required_output artifacts are present in `available_outputs`. If missing, execute the necessary processing steps to generate them. When required_output is not in available_outputs, use the tool that produces this output before attempting publication.

## Final Validation Requirement
Use the publish tool exclusively when all deliverable components are present in the confirmed inventory. This prevents premature submission and ensures complete artifacts.

## Door Positioning Sequence
Resolve door positions only after completing wall construction and floor slab creation. This ensures accurate alignment with structural elements.
