

## Prerequisite Installation
Always install the Runtime component first as it is a universal prerequisite for all other components.

## Dependency Chain
Follow the installation sequence: Runtime → Glyph → Font → Text → [Target Component]. This ensures proper dependency fulfillment and minimizes redundant calls.

## Core Installation Strategy
1. **Inspect first**: Always use `inspect` to verify available_outputs and starting_stock before installing any components.
2. **Target focus**: Only install components explicitly required for the `required_output` specified in the work order.
3. **Submit immediately**: Once `required_output` is present in available_outputs, use `submit_installation` without installing additional components.

## Prerequisite Validation Rule
Before installing any component, use the `inspect` tool to verify that all required prerequisites are already present in available_outputs. Never install a component if its required output is already present (avoids voiding the image).
