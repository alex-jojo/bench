component-upgrade

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. Install components in sequential order: runtime → glyph → font → text → [target outputs] (export_ready/pdf_ready/etc.)
2. Before installing any component, inspect available_outputs to confirm all required prerequisites are present
3. For Export installation: verify print_ready is available before installing export_ready
4. For PDF installation: confirm layout_ready, text_ready, and runtime_ready are available
5. Only install Preview components when explicitly listed as required_output
6. For Screen installation: ensure layout_ready and text_ready are available
7. Submit only when all requested outputs are in available_outputs