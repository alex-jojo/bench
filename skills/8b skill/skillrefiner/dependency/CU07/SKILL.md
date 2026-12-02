component-upgrade

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. Install components in sequential dependency order: runtime → glyph → font → text → layout → screen → [additional components] before installing final output components (preview, export, etc.)
2. Verify all prerequisites are in available_outputs before installation using inspect tool
3. Install required_output component last in sequence after all dependencies are fulfilled
4. Submit only when all requested outputs are fully installed and validated
5. For components with documented dependencies (font, preview, export), explicitly check layout_ready and other prerequisites before installation

### Guardrails
- Mandatory inspection of available_outputs before any installation attempt
- Prevent installation of components with missing_processing_prerequisite errors
- Maintain installation order to avoid irreversible image voiding
- Prioritize dependency chain readiness before target component installation