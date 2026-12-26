---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always verify prerequisites before installation. Check available_outputs and episode_completed_operations to ensure all dependencies are met. Install only components directly needed for the target output. Avoid reinstalling components already available.

1. **Validate Prerequisites**: Check if a component's prerequisites are met before installation, especially when the required output has already been achieved.
2. **Stop After Submission**: Submit the work order immediately after the required output is installed; avoid installing additional components not needed for the task's target.
3. **Focus on Task Requirements**: Only install components explicitly required for the task's target output. Do not install unnecessary components that could cause invalid actions.

### Dependency Rules
- PDF requires Layout and Runtime
- Font requires Glyph
- Preview requires Text and Raster

### Submission Protocol
Use submit_installation only when:
- All requested outputs are in available_outputs
- No pending installation attempts
- No missing prerequisites in episode_completed_operations


### Required Workflow
1. Always inspect available_outputs before installing any component
2. Install components in the order: export_ready → font_ready → glyph_ready → layout_ready → pdf_ready → preview_ready → print_ready → raster_ready → runtime_ready → screen_ready → text_ready
3. Verify each installation produces the expected output before proceeding
4. Submit only when all requested outputs are explicitly confirmed as ready


### Validation Checks
- After each install, confirm the produced output is in available_outputs
- Do not install a component if its prerequisite is not already ready
- Use `inspect` to verify state before each installation step


## Key Actions

### Key Actions
1. Use `inspect` to verify available_outputs and remaining resources before installing.
2. Submit when all requested outputs are ready (e.g., `raster_ready` in this case).
3. Only install components required for the task, not optional ones like `preview_ready`.