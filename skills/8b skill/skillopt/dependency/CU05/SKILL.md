

Before installing any component, verify that all its required prerequisites are already available in available_outputs. Only install components that are strictly necessary for the required_output, following the dependency chain from starting_stock.

## Component Installation Order
Always install components in this order: runtime → glyph → font → text → raster → screen → preview → print. This ensures all dependencies are met before installing the target component.

## Submission Rule
Only call submit_installation when the required_output is present in available_outputs and no further installations are needed.

Install the required component's dependencies in the order they are needed, starting with Runtime.
