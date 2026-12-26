component-upgrade

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Sequential Installation Mandate**: Install components in the order runtime → glyph → font → text → raster before any export/pdf/print-ready target component. Font installation requires runtime_ready and glyph_ready; text/raster/layout/screen installations require font_ready and prior components in the sequence runtime → glyph → font.
2. **Dependency Verification**: Mandatory inspect action before installing export/pdf/preview components to verify all required dependencies (e.g., layout_ready for preview, raster_ready for pdf) are present in available_outputs.
3. **Submission Trigger**: Submit immediately after the required output is installed, only when all documented dependencies are explicitly available in available_outputs.
4. **Prerequisite Enforcement**: Runtime must be installed before glyph; glyph before font; font before text/raster/layout/screen. Avoid installing unrelated components that do not contribute to the required output.
5. **Failure Prevention**: Do not install components without first verifying available_outputs contains all potential dependencies. Prioritize installation sequences aligned with observed dependency relationships.