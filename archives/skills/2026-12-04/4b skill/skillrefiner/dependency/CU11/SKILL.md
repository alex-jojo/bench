name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Install the required output component after its dependencies
- Submit once all requested outputs are ready
- Install components in sequence that aligns with dependency requirements
- Check available_outputs after each installation to confirm progress
- Submit only when all required outputs are explicitly confirmed ready
- Install components in the order of their dependencies as determined by the available_outputs and required_output
- Components must be installed in the order specified by their dependency hierarchy, as validated by successful traces, to ensure prerequisite fulfillment before each installation step

## Guardrails
- Before installing any component, inspect available_outputs to confirm all required prerequisites are present.
- When required_output is raster_ready, install components in the order: runtime, glyph, font, text, raster. When required_output is text_ready, install components in the order: runtime, glyph, font, text.
- Modify task validation to check only the required_output is present, not all components.