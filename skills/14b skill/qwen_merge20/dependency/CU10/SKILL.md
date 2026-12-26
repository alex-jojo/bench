

```markdown
# CU10 Component Installation Skill

## Application Procedure
1. **Inspect** available_outputs and starting_stock to identify missing components for required_output.
2. **Install missing components** in a prerequisite-ordered sequence:
   - Start with `runtime_ready` (foundational for most components).
   - Follow with dependent components (e.g., `glyph`, `font`, `text`, `raster`, `layout`, `pdf`, `export`, `preview`, `screen`, `print`).
   - Reuse already installed components (e.g., `runtime_ready` from starting_stock).
3. **Submit** via `submit_installation` only when all required outputs are explicitly listed in available_outputs.

## Conditional Rules
### Prerequisite Checks
- **Install only if prerequisites are met**: 
  - `export_ready` requires: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, `pdf_ready`.
  - `layout_ready` requires: `runtime_ready`, `glyph_ready`, `font_ready`.
  - `preview_ready` requires: `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `screen_ready`.
  - `screen_ready` requires: `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`.
  - `print_ready` requires: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`.
  - `pdf_ready` requires: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, `layout_ready`.
  - `text_ready` requires: `runtime_ready`, `glyph_ready`, `font_ready`.
  - `font_ready` requires: `runtime_ready`, `glyph_ready`.

- **Failure Handling**: Installing a component without prerequisites voids the image. Reuse completed outputs to avoid this.

### Resource Constraints
- **Work Units**: Each installation consumes 1 work unit (if available). Minimize calls by installing only required components.
- **Submission**: Costs 0 work units. Submit immediately after all required outputs are ready.

### Installation Order Flexibility
- **Independent Components**: Legal installations may be reordered (e.g., `font` and `glyph` could be swapped if dependencies are satisfied).
- **Subset Validity**: Unconfirmed whether subsets of components (e.g., skipping `raster` for `pdf`) could suffice. Test via inspection.

## Unresolved Cases
1. **Alternative Orders**: No evidence confirms if reordering components (e.g., `font` before `glyph`) would work for all cases.
2. **Optional Components**: Unclear if some components (e.g., `layout` for `pdf`) are strictly required or optional.
3. **Unspecified Dependencies**: Some components (e.g., `preview`, `print`) may have untested prerequisites beyond the observed chain.
4. **Dependency Logic**: Tool descriptions do not explicitly state dependencies; all rules are inferred from trajectories.
5. **Resource Exhaustion**: No evidence confirms if work units or remaining calls affect installation prioritization.

## Preserved Alternatives
- **Component-Specific Rules**: 
  - `export_ready` might require `layout_ready` or `raster_ready` (untested).
  - `print_ready` could depend on `export_ready` or `screen_ready` (unconfirmed).
- **Tool Reuse**: Reuse `inspect` to verify available_outputs before installing components with uncertain prerequisites.
- **Submission Timing**: Delaying submission after achieving required_output risks installing unrelated components (e.g., `screen` after `text_ready`).

## Key Constraints
- **Single-Use Installation**: Reinstalling a component already in available_outputs voids the image.
- **Irreversible Failures**: Any installation attempt with missing prerequisites ends the order.
- **Minimalism**: Only install components explicitly needed for required_output.
```

---

**Note**: This skill synthesizes 20+ provisional rules into a unified strategy. It prioritizes prerequisite checks, minimizes calls, and avoids irreversible failures. Unresolved cases are explicitly noted for future validation.