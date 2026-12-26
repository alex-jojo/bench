name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Dependency Rules
1. **Foundational Order**: Install Runtime → Glyph → Font → Text before any higher-level components (Layout, Screen, Preview, PDF, Export). Text must precede Layout, Screen, or Preview.
2. **PDF Requirements**: install_pdf requires layout_ready and export_ready. PDF depends on Runtime, Glyph, Font, Text, and Layout.
3. **Export Requirements**: install_export requires pdf_ready, layout_ready, and all foundational components (Runtime, Glyph, Font, Text).
4. **Preview Requirements**: install_preview requires export_ready and layout_ready.
5. **Mandatory Prerequisite Check**: Before installing any component, use inspect to confirm all required prerequisites are present in available_outputs. Submit immediately when required_output is achieved, blocking further installations.