

## Rule: Required Output Verification
Before using the publish tool, use the inspect tool to confirm all required outputs are in available_outputs. If missing, execute the processing steps needed to generate them, including prerequisite operations from the tool's produces list.

## Rule: Mandatory Processing Chain
If the required_output is not in available_outputs, execute the processing steps that produce it in the correct order, ensuring all prerequisite operations from the tool's produces list are completed first.

## Publish Final Deliverable
Use the `publish` tool **only after** confirming all required outputs (e.g., `walls_with_openings`, `floor_slabs`) are in the inventory. This ensures complete artifacts are available for acceptance.

Split intersections and weld endpoints to form a wall network before proceeding with wall construction or modification operations.
