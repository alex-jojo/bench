

## Rule: Required Output First
Always check if `required_output` is in `available_outputs`. If not, install only the components strictly necessary to create it. Do not install unrelated components.

## Rule: Prerequisite Check
Always use the inspect tool to verify available_outputs and required prerequisites before installing any component. Only install components explicitly needed for the required_output, based on the system's dependency rules. Verify all dependencies for the target output are available before installation.

## Rule: Early Submission
Once `required_output` is in `available_outputs`, use `submit_installation` immediately. Do not perform additional installations.

## Component Installation Order
Install prerequisite components in the order: Runtime → Glyph → Font → Text → Layout/Raster/Screen/Preview/Print. Always submit after all required outputs are available in available_outputs.
