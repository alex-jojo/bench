---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Rules
- install_runtime is a mandatory first step. install_glyph requires runtime_ready. install_font requires glyph_ready. install_text requires font_ready. install_raster requires text_ready. install_pdf requires raster_ready. install_layout requires font_ready. install_screen requires layout_ready. install_preview requires screen_ready. install_print requires preview_ready.
- The required_output must be installed after all components in the sequence [runtime, glyph, font, text, raster], with each component's output explicitly present in available_outputs before installation.
- Once the required_output is achieved, submit_installation is mandatory. Any installation after the required_output is achieved voids the image.
- install_export is voided when its prerequisites are unmet, but the exact prerequisite remains unresolved.

## Acceptance
- Submit when every requested output is ready. Submission ends the work order.
- If the required_output is not the final component in the sequence, submission must occur immediately after achieving it.

## Exceptions
- install_glyph does not require runtime_ready in all cases, but runtime_ready is generally required for subsequent components.
- install_export's exact prerequisite is unresolved and must be inferred from the dependency chain.

## Key Observations
- Trace CU10-R05 shows install_glyph can be done after runtime without runtime being a prerequisite for glyph_ready.
- Trace CU10-R02 and CU10-R08 confirm install_export failures due to unresolved prerequisites.
- Trace CU10-R16 highlights that required_output must be installed, not skipped.
