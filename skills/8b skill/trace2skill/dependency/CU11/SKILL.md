---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Prerequisite Installation Order
Install components in this sequence: Runtime, Glyph, Font, Layout, PDF before dependent components like Screen and Text. Verify dependencies via available_outputs inspection before proceeding.

## Work Unit Management
Reduce work units by 1 per installation step. Never install without sufficient work units. Check remaining resources after each operation.

## Incremental Verification
Use inspect after every installation to confirm outputs (e.g., runtime_ready, glyph_ready). Validate progress toward target state by checking available_outputs.

## Submission Criteria
Only call submit_installation when all required outputs (e.g., text_ready) are explicitly in available_outputs. Final validation must confirm complete workflow success.

## Error Prevention
Avoid: installing without prerequisites, proceeding with depleted work units, or submitting before required outputs are ready.

⚠️ Installing a component without its prerequisites (e.g., layout without runtime/font/glyph) permanently voids the image. Always validate dependencies through observations before installation.


## New Section

## Critical Workflow Steps
- **Install prerequisites first**: Verify and install foundational components (Runtime, Glyph, Font) before target components (Layout, Export, Print) to avoid irreversible image voidance.
- **Track outputs through observations**: After each installation, confirm available_outputs contain expected components (e.g., runtime_ready, glyph_ready) before proceeding.
- **Install sequentially**: Follow dependency chains (e.g., install_export → install_font → install_text) to ensure prerequisites are met.
- **Monitor work units**: Install one component at a time and only proceed when resources remain for final submission.
- **Submit immediately upon completion**: Once all requested outputs are ready, submit the work order to minimize unnecessary steps.