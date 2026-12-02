# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Installation Workflow
1. Always inspect available_outputs before installing components to verify prerequisites and validate required_output
2. Prioritize critical components (e.g., layout_ready, text_ready, font_ready) before dependent components like PDF or Export
3. Install in dependency order (prerequisites first) to avoid irreversible failures
4. Monitor work units and avoid non-essential installations
5. Submit immediately upon completing required outputs to prevent invalid actions

⚠️ *Never install components not explicitly required by the target output.*

- Use `inspect` before each installation to confirm available outputs
- If work units fall below 3, pause non-essential installations and prioritize critical paths
- Always validate installed components are *direct prerequisites* for the required_output


## New Section

## Dependency Installation Warnings

**Do not** install components without verifying:
- All required prerequisites are present in available_outputs
- The installation order satisfies dependencies for the target output
- Existing outputs can fulfill component requirements before installing new ones

## New Section

## Key Workflow Patterns
1. **Dependency Order**: Install foundational components (Runtime, Glyph, Font) first to establish system capabilities; install target components (Raster, Screen, Preview) only after prerequisites are complete.
2. **Validation Checkpoints**: Verify `available_outputs` after each installation; submit only when all requested outputs in `required_output` are ready.
3. **Resource Efficiency**: Track work units throughout installation; install only missing components from `available_outputs` to preserve units for submission.
4. **Incremental Inspection**: Use `inspect` after each installation to track progress and identify missing components.
5. **Single-Use Strategy**: Maintain uninterrupted installation sequences to avoid irreversible state changes and preserve work units

## New Section

## Critical Workflow Steps
1. Verify starting_stock and required_output before installation
2. Install prerequisites in dependency order (Runtime → Glyph → Font → Raster → Screen)
3. Monitor work units before critical installations
4. Submit only when all requested outputs are confirmed ready via `inspect`

See [workflow-patterns.md](references/workflow-patterns.md) for detailed dependency patterns and verification routines

## File references/workflow-patterns.md

## Dependency Verification Workflow
1. Start with `inspect` to confirm starting_stock
2. Install components in dependency order (e.g., font -> glyph -> pdf)
3. After each installation, use `inspect` to verify outputs
4. Final inspection before `submit_installation`

## Critical Component Rules
- PDF requires font/glyph readiness
- Always check available_outputs before installation
- Failed installations permanently void the image

## Dependency Order Examples
Text → Font → Glyph → Layout → Export

## Verification Steps
1. inspect
2. install
3. inspect
4. repeat

## Submission Rule
Only submit when exactly "pdf_ready" is in available_outputs

