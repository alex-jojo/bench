# Install Export and Preview Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install `export_ready` and `preview_ready` components on the workstation, ensuring all prerequisites are met before submission.

## Possible Strategies
1. Verify foundational components (layout, pdf) are installed via sequential dependency chain
2. Install Export and Preview components in parallel when prerequisites are satisfied
3. Submit installation once both target outputs are confirmed

## Retrieved Lessons
- Use sequential-component-installation for core dependencies when needed
- Validate prerequisite components before installing target outputs
- Avoid reinstalling components already present in starting_stock

## Execution Checklist
- [ ] Inspect available_outputs to confirm missing components
- [ ] Install layout_ready (if not present) using install_layout
- [ ] Install pdf_ready (if not present) using install_pdf
- [ ] Install export_ready using install_export
- [ ] Install preview_ready using install_preview
- [ ] Submit installation via submit_installation when both outputs are confirmed

## Cautions
- Do not install components already present in starting_stock
- Ensure work_units remain sufficient for all operations
- Verify no prerequisite components are missing before installation
- Missing prerequisites at any step causes irreversible failure
- Submission is only valid when both export_ready and preview_ready are present