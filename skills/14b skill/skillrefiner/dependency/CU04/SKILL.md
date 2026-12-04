Complete work orders using dependencies learned from the current instance's recorded experience.

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order. Before installing any component, inspect available_outputs and episode_completed_operations to verify all prerequisites are explicitly satisfied.

## Key Rules
1. Install Runtime before Glyph, and install Glyph before Font, Text, and Layout components to satisfy their prerequisites.
2. Install Runtime, Glyph, Font, Text, Layout, and PDF in sequence before attempting Export, Print, or Raster components.
3. For Export installation, explicitly verify Layout and PDF prerequisites in addition to runtime_ready via inspection.
4. Submit only after all required_output dependencies are explicitly satisfied through inspection of available_outputs.
5. Use inspect tool to confirm required outputs are present before submission or installation of dependent components.