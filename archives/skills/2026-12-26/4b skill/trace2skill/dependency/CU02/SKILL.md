---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Installation Sequence
Install components in the order: install_runtime → install_glyph → install_font → install_text → install_layout → install_screen. This ensures prerequisite components are available for subsequent installations.

### Available Outputs Check
Monitor available_outputs to verify component states. Only install components not already marked as ready in the supplied image.

### Verification Step
After each installation, inspect available_outputs to confirm the produced component is marked as ready before proceeding.

### Submission Criteria
Submit the work order **only** when all requested outputs are confirmed available in available_outputs. Do not submit until the final output (e.g., "screen_ready") is verified.

### Prohibition Against Reinstalling
Do not install components already available in available_outputs. This permanently voids the image and ends the order.

### Work Unit Efficiency
Use work units only when necessary to complete required installations. Avoid redundant steps that consume units without progressing toward required_output.


### Validation Checkpoints
- Check available_outputs before installation
- Confirm all prerequisites are installed
- Only install components explicitly needed for the required output
- Verify required output matches the component to install
- Ensure no unnecessary components are installed
- Confirm no missing prerequisites for any installed components


### Key Actions
1. Always confirm the required output and install its corresponding component first (e.g., `install_print` for `print_ready`).
2. Check all prerequisites for an installation before attempting it.
3. Avoid installing non-essential components unless explicitly required.
4. Use `submit_installation` only when all requested outputs are ready.
