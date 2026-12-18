name: component-upgrade
description: Complete work orders by enforcing mandatory prerequisites, final required output, and mandatory components.

rules:
- starting_stock: [runtime_ready]
- mandatory_install_order: [runtime_ready -> glyph_ready]
- prerequisites:
  - install_export: layout_ready
  - install_preview: layout_ready
  - install_print: layout_ready
  - install_screen: layout_ready
  - install_pdf: layout_ready and text_ready
  - install_raster: mandatory
- final_required_output: must be last installed component
- submission: requires all requested outputs to be present

actions:
1. install_runtime
2. install_glyph
3. install_layout
4. install_text
5. install_raster
6. install_required_output (export/pdf/print/screen)
7. submit_installation