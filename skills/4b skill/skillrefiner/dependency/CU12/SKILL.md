---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Rules
- Install components in the sequence: runtime → glyph → font → layout → pdf → export for export_ready. Installing export before layout/pdf voids the image.
- For required_output, follow the sequence demonstrated in successful traces (e.g., runtime → glyph → font → text → raster) to ensure prerequisite fulfillment.
- Install_runtime before glyph to enable glyph_ready; otherwise, glyph_ready cannot be achieved.
- Install any missing component (regardless of direct relation to target output) as long as it is not already present.
- Submit only when all requested outputs are ready; otherwise, installation voids the image.
- Install_attempt requires all prerequisites from available_outputs to be present; otherwise, installation voids the image.
- Preview and screen installations require unresolved dependencies not listed in available_outputs, leading to candidate_void.

## Key Observations
- CU12-R01: export_ready requires runtime → glyph → font → layout → pdf → export sequence.
- CU12-R05: runtime must be installed before glyph for glyph_ready.
- CU12-R15: runtime → glyph → font → text → raster sequence for raster_ready.
- CU12-R02: install_export failed due to missing prerequisites.
- CU12-R12: preview_ready failed due to missing prerequisites.
- CU12-R18: screen_ready failed due to unresolved dependencies.

## Conflicts Resolved
- Cluster 1 (positive): font_ready can be installed independently of runtime/glyph for non-required outputs.
- Cluster 100 (negative): screen_ready requires unresolved dependencies not listed in available_outputs.
- Cluster 101 (negative): install_attempt voids image without all prerequisites.
