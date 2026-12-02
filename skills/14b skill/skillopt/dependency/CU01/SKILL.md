

## Core Installation Sequence
1. Always install `install_runtime` first as universal prerequisite
2. Follow dependency chain: `install_glyph` → `install_font` → `install_text` → `install_layout`
3. Install target component last after dependencies are satisfied
4. Submit immediately when required_output appears in available_outputs

## Prerequisite Validation
Always use the `inspect` tool first to verify which components are already installed and identify prerequisites for the target component. Do not assume dependencies based on available outputs.

## Dependency Mapping
If the target component has known prerequisites (e.g., Preview requires Text), install those first. Use the `inspect` tool to confirm prerequisites are met before installing the target component.

## Component Dependency Assumptions
- Runtime is prerequisite for all components
- Glyph is prerequisite for Font and Text
- Font is prerequisite for Text
- Layout requires Font and Text
