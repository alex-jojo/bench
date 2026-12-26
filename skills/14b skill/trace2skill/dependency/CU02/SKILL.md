# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Installation Strategy

1. **Target-Centric Installation**: Only install components directly required by the target output (e.g., `text_ready` requires `font_ready` and `runtime_ready`). Skip unrelated components (e.g., Screen for `text_ready`).
2. **Prerequisite Validation**: Use the `inspect` tool before installing any component to confirm all prerequisites in `available_outputs` are satisfied. Check `episode_completed_operations` for prior installations.
3. **Dependency Verification Protocol**:
   a. Use `inspect` to identify dependencies for the target component
   b. Confirm prerequisites are present in `available_outputs` or have been installed
   c. Install missing prerequisites first (e.g., Layout before Preview)
4. **Efficient Execution**:
   a. Avoid redundant installations by focusing only on required outputs
   b. Submit immediately when all requested outputs are ready using `submit_installation`
   c. Do not install components with unmet prerequisites to prevent image voiding

For detailed dependency verification steps, see [references/dependency-checks.md](references/dependency-checks.md).


## Critical Dependency Sequences
Install components in this order to avoid image voiding:
- **For PDF/Export**: Runtime → Glyph → Font → Text → Layout → PDF → Export
- **For Screen/Preview**: Runtime → Glyph → Font → Text → Layout → Screen → Preview
- **For Raster**: Runtime → Glyph (verify runtime_ready and glyph_ready before installation)
- **For Print**: Runtime → Glyph → Raster (prerequisites for Print)

## Inspection and Verification
1. Confirm starting_stock contents and required_output before acting
2. Use inspect to verify pre-installed components and dependency readiness
3. Avoid redundant installations of already-ready outputs

## Workflow Protocol
Follow this minimal sequence:
1. Inspect starting_stock and available_outputs to identify missing components
2. Install only required components in dependency order (e.g., install_runtime → install_glyph → install_font)
3. Submit_installation immediately after required output appears in available_outputs
4. Conserve work units by avoiding unnecessary installations

## Submission Guidelines
- Submit only after target output (e.g., pdf_ready) is confirmed in available_outputs
- Never submit before all dependencies are complete
- Immediate submission prevents image voiding from pending installations


## Key Dependencies
- Print requires Runtime, Glyph, and Raster prerequisites
- Raster requires Runtime → Glyph sequence (verify runtime_ready and glyph_ready before installation)
- Screen requires Runtime → Glyph → Font → Text → Layout sequence
- Text requires Runtime → Glyph → Font sequence

## Initial Stock Handling
Always assume starting_stock contains no pre-installed components. Verify available_outputs after each install step to track progress.


## File references/dependency-checks.md

---
name: dependency-checks
description: Steps to verify component prerequisites before installation
---

# Dependency Verification Checklist

## Before installing any component:
1. Use the `inspect` tool to review:
   - `available_outputs` (current state of the image)
   - `episode_completed_operations` (already installed components)
2. Check if the target component's documentation lists prerequisites
3. Confirm all prerequisites are present in `available_outputs` or have been installed
4. If any prerequisite is missing, install it first

## Example workflow for raster_ready:
1. Inspect → confirm `runtime_ready` is present (required for raster)
2. If `raster_ready` has no other prerequisites, submit immediately
3. Do not install unrelated components like `font_ready` or `layout_ready`

