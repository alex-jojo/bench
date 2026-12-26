component-upgrade

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Processing rules
1. Install components in dependency-aware sequence: runtime → glyph → font → text → layout as mandatory prerequisites before installing target components (pdf/raster/print/export/preview/print)
2. Verify all prerequisites are installed before attempting to install dependent components (e.g., print_ready requires raster_ready)
3. Only install components explicitly required by requested_output; avoid optional components that introduce unmet dependencies
4. Inspect available_outputs before installation attempts to ensure no missing prerequisites
5. Maintain installation order that satisfies observed dependencies while allowing independent component reordering where explicitly permitted
6. Complete all required components in the installation sequence before submission
7. Avoid skipping components in observed successful installation chains
8. Do not install components after achieving required output that could introduce missing prerequisites

## Failure prevention
- Guardrail: Installation must be preceded by inspection of available_outputs
- Guardrail: Print_ready requires raster_ready to be installed first
- Guardrail: Do not install non-target components that could create unmet dependencies
- Guardrail: Follow documented prerequisite sequences for critical components (runtime → glyph → font → text → layout)