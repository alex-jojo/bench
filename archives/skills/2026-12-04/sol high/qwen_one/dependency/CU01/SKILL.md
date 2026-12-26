# Plan a minimal locked-component installation

Use `required_output` to set the scope and `starting_stock` to seed the ready set. The following routes reproduce accepted installs from an empty image; when Runtime is supplied, start at Glyph. Each name stands for `install_<name>` and its corresponding `<name>_ready` output.

- **Text trunk:** `Runtime → Glyph → Font → Text`
- **Document branch:** `Text → Layout → PDF → Export`
- **Display branch:** `Text → Screen → Preview`
- **Print branch:** `Glyph → Raster → Print`

Stop each route at the requested component. For multiple targets, combine the missing steps, install shared components once, and order each install after its prerequisites. Raster and the Font/Text path can be processed in either order after Glyph: the runtime-stock Print run installed Raster before Font/Text, while the runtime-stock Raster run installed it afterward. Screen and Layout also succeeded without each other.

**What the evidence establishes.** PDF failed at step 4 of the runtime-stock Text run with Text ready but Layout absent; it succeeded immediately after Layout in the accepted PDF run. Preview failed at step 4 of the runtime-stock Preview run before Screen, but succeeded immediately after Screen in the accepted run. Neither Raster nor Layout substituted for Screen in the failed Layout run. Export succeeded after PDF and failed with Text and Raster ready but both Layout and PDF absent. Keep PDF in the Export plan: no attempt isolated Layout without PDF. These are supported routes, not a complete map of direct checks: early trunk links and Raster-before-Print were not tested by omission, and the Screen failure lacked both Font and Text. Stock other than Runtime was not tested; do not assume an unlisted ancestor is ready or that a supplied descendant needs reinstalling.

**Execute and deliver.** Reuse ready outputs, and skip inspection when stock and receipts already establish state. `episode_completed_operations` omits supplier work; `available_outputs` includes it. Budget one work unit and one call per missing install, plus one call for `submit_installation`. With no work units an install has no effect; a duplicate or missing-prerequisite install can void the only image. An `invalid_action_format` receipt executed no action.

Submit once every requested output is ready on the unvoided image. `processing_completed` confirms an install even if the score is flat or a later step fails; only `publication_accepted` confirms delivery. The runtime-stock Font run had Font ready at step 2 but later voided the image trying PDF. Once the goal is ready, submit rather than adding unrelated components.