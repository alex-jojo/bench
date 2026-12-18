

## Dependencies
- install_export requires layout_ready and text_ready
- install_pdf requires layout_ready and text_ready
- install_preview requires layout_ready and text_ready
- install_print requires layout_ready, preview_ready, and text_ready
- install_text requires font_ready and glyph_ready
- install_raster requires text_ready and layout_ready
- install_glyph requires runtime_ready
- install_font requires glyph_ready
- install_text requires font_ready
- install_layout requires text_ready

## Installation Order
- install_runtime must be executed first
- install_glyph requires runtime_ready
- install_font requires glyph_ready
- install_text requires font_ready
- install_layout requires text_ready
- required_output must be installed last before submit_installation

## Validation
- submit_installation only succeeds when required_output is available
- Installing a component with missing prerequisites voids the image and ends the order
- Available_outputs must include all prerequisites before installation
- State transitions: installing a component adds its output to available_outputs. Submission ends the order and confirms the required_output is present

## Component Installation Rule

- **Install Only Required Output**: Install only the component producing `required_output`. Installing any other component triggers prerequisite checks for that component, which must be satisfied by available_outputs. This ensures dependencies are met through sequential installation of prerequisite components.
