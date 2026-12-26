# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from work-order histories. Specifically focus on: (1) Identifying required_output components, (2) Verifying their presence in available_outputs, and (3) Submitting immediately when requirements are met without installing unnecessary components.


## Learning objective

## Prerequisite Verification
Always use the inspect tool to verify a component's prerequisites are met before installation. This prevents irreversible image voids from missing dependencies.

## Target-Focused Installation
Install only components directly required for the target output. Avoid installing unrelated components like Glyph, Font, Layout, or Text unless they are prerequisites.


### Installation Workflow
1. Use `inspect` to verify available outputs and identify prerequisites for the target component.
2. Only install components explicitly required for the target output (e.g., `raster_ready`).
3. Avoid installing unrelated components like `font`, `text`, or `screen` unless they are prerequisites.
4. Confirm all prerequisites are met before attempting installation.
5. Submit immediately when the target output is ready.

### Critical Rules
- Installing components with unmet prerequisites permanently voids the image.
- Each unnecessary installation wastes work units and increases failure risk.
- Use `inspect` before every installation attempt to validate readiness.


### Installation Sequence Guidelines
1. Verify starting_stock and required_output to identify needed components.
2. Install prerequisites in this order: Runtime → Glyph → Font → Layout → PDF → Export.
3. For PDF readiness, strictly follow Runtime → Glyph → Font → Layout → PDF sequence (deviating voids the image).
4. Track work units to avoid exceeding available resources (e.g., install only necessary components).

### Critical Dependency Chains
1. **Preview**: Runtime → Glyph → Font → Text → Screen → Preview
2. **Print**: Runtime → Glyph → Font → Layout → PDF → Raster → Print
3. **Screen**: Runtime → Glyph → Font → Text (required before Screen)
4. **Raster**: Runtime → Glyph → Font → Layout → PDF → Raster
Always verify each intermediate output (e.g., runtime_ready, glyph_ready) with `inspect` before proceeding.


### Resource Management
- Start with 11 work_units (1 per installation attempt)
- Track consumption: Each `install_*` tool uses 1 unit
- Avoid installing beyond available resources
- Use `inspect` to check remaining work_units and available_outputs after each step


### Submission Protocol
- Submit immediately when required_output is present in available_outputs.
- Avoid installing unnecessary components (e.g., skip Export if only PDF is needed).
- Confirm no work units are consumed during submission (costs 0 work units).
- Never submit before dependencies are fully installed to prevent image voiding.

### Submission Validation
1. Only call `submit_installation` when required_output is explicitly in available_outputs
2. Confirm all dependencies are complete (e.g., screen_ready for Preview, print_ready for Print)
3. Never submit before verifying the final output exists in available_outputs
4. Use `inspect` to validate episode_completed_operations matches required dependencies


### Installation Verification Protocol
1. After each install, use `inspect` to confirm the expected output appears in available_outputs
2. If a component fails, check starting_stock and episode_completed_operations for missing prerequisites
3. For complex chains (e.g., Print), validate intermediate steps (layout_ready, pdf_ready) sequentially


### Dependency Validation Workflow
- Before installing any component, run `inspect` to confirm prerequisites are met.
- Cross-reference required outputs with the dependency checklist in [references/dependency-checklist.md](references/dependency-checklist.md).
- Always check `available_outputs` for prerequisites before installation.
- Skip components with unmet prerequisites to avoid image voiding.

## File references/dependency-checklist.md

---
name: dependency-checklist
description: Component dependencies for the work order system
---

# Component Dependency Checklist

## Required Prerequisites

| Component     | Required Prerequisites                     |
|--------------|--------------------------------------------|
| Print        | layout_ready, runtime_ready                |
| Preview      | raster_ready, text_ready                   |
| PDF          | layout_ready, font_ready                   |
| Glyph        | font_ready, runtime_ready                  |
| Export       | layout_ready, raster_ready                 |
| Screen       | text_ready, runtime_ready                  |
| Layout       | runtime_ready                              |
| Raster       | runtime_ready                              |
| Font         | runtime_ready                              |
| Text         | runtime_ready                              |
| Runtime      | (none)                                     |

