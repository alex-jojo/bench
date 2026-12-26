name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Install components in the exact sequence: runtime → glyph → font → text → layout → pdf → export
- Submit only when all requested outputs are explicitly confirmed in available_outputs
- Install dependencies in the correct order if required
- Verify all prerequisites are available before installation
- Only install components explicitly listed in required_output

## Guardrails
- Require 'layout_ready' and 'pdf_ready' as prerequisites for 'install_print'
- Disallow installation of non-required components (e.g., raster, screen) unless explicitly needed
- Prevent premature submission when required_output is not fully realized