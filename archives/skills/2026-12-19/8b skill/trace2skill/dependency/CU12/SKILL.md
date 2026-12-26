---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Before installing any component: 1. Verify all prerequisites are in available_outputs using `inspect`. 2. Confirm the component is strictly necessary for the required_output. 3. Avoid installing components outside the explicitly requested output chain. 4. Prioritize minimal installation to prevent dependency conflicts. Failure to validate dependencies or installing unrelated components voids the image. Submit immediately when all requested outputs are ready.


## New Section

## Workflow Guidelines
- Install only the components directly required for the target output (e.g., Font for "font_ready").
- Always inspect `available_outputs` after installation to confirm the expected output is present.
- Prioritize the minimal path to the target, avoiding unnecessary components like Runtime or Glyph.
- Use `inspect` after every installation to validate available_outputs and detect missing prerequisites.
- Stop installation immediately if any prerequisite is missing.

## New Section

## Critical Dependency Checks
- Never install a component if its prerequisites (e.g., layout_ready, text_ready) are missing.
- Follow installation order strictly based on documented dependencies.
- Avoid installing components not in `required_output` or its dependencies.
- Proceeding with installation after submission or skipping prerequisite checks is prohibited.
## Proven Strategies

- **Core Component Prioritization**: Install foundational components (Runtime, Glyph, Font, Export) first. Follow dependency chains like Font → Text, Raster → Screen to satisfy prerequisites.
- **Progressive Verification**: After each installation, check `available_outputs` to confirm component readiness and detect failures early. Install only components directly needed for the target output.
- **Timed Submission**: Submit only when all requested outputs (e.g., `text_ready`, `raster_ready`) are explicitly listed in `available_outputs`. Avoid premature submission with incomplete components.
- **Minimal Installation**: Verify starting_stock and required_output before installation. Use `inspect` to confirm prerequisites and ensure each step aligns with task requirements.
