

## Prerequisite & Scope Compliance
1. Always verify if a component is strictly necessary for the required_output.
2. Before installation, use `inspect` to confirm available_outputs contain all prerequisites for the target component.
3. Do not install components unrelated to the required_output or its dependencies.

## Component Installation Workflow
1. Always install Runtime first as foundational dependency
2. Follow with Glyph, Font, and Raster in sequence
3. Install target component last
4. Submit only when all required outputs are available in available_outputs
