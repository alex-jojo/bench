---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Install components in this dependency order: runtime → glyph → font → layout → pdf → export. Verify available_outputs after each installation step. Prerequisite components must be installed before target components to avoid irreversible failures. Reuse available outputs to minimize redundant work and conserve resources. Submit only when all requested outputs (e.g., `export_ready`) are explicitly available in `available_outputs`.

### Key Strategies
- Prioritize components directly required for required_output
- Avoid installing non-essential components (e.g., screen_ready/export_ready) before critical prerequisites
- Batch install all required components before submitting
- Always inspect `available_outputs` before installation
- Confirm installed components align with required_output's dependencies
- Validate installation order: runtime → glyph → font → layout → pdf → export

**Critical Failure Consequence:** Installing components without prerequisites permanently voids the image

## Submission Criteria
- Submit only when all required outputs are explicitly available in `available_outputs`
- Avoid partial inspections; track readiness through installation order
- Confirm `screen_ready` or equivalent final output before submission

## Prevention Checklist
- Verify all prerequisites are in `available_outputs` before installation
- Confirm component dependencies are met through inspection
- Avoid redundant installations that consume work units
- Submit as soon as required_output (e.g., `layout_ready`) is complete
- Track completed operations in `episode_completed_operations` to prevent reinstallation


## Learning objective

## Workflow Steps
1. Use `inspect` to confirm starting_stock and target outputs
2. Install components sequentially according to dependency order: runtime → glyph → font → layout → pdf → export
3. After each installation, verify `available_outputs` contains the new component
4. Submit only when `export_ready` is in `available_outputs` and all required outputs are explicitly available