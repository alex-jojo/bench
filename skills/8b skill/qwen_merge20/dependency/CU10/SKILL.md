

```markdown
# Skill: Sequential Component Installation with Dependency Validation for Target Output

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to identify `starting_stock` and available_outputs. Note all pre-installed components and work unit count.
2. **Identify Required Output**: Confirm the target output (e.g., `export_ready`, `font_ready`, `pdf_ready`) from the task's `required_output`.
3. **Install Prerequisites**: Install components in an order that satisfies dependencies inferred from observed trajectories (e.g., `runtime`, `font`, `glyph`, `text` for `export_ready` or `preview` for `print_ready`). Avoid redundant installations.
4. **Validate Prerequisites**: Before installing the target output, verify all inferred prerequisites are present in `available_outputs` using `inspect`.
5. **Install Target Output**: Execute `install_<component>` for the target output only if all prerequisites are met.
6. **Submit Installation**: Call `submit_installation` **only** when the target output is in `available_outputs` and no prerequisites are missing. Ensure all required outputs are explicitly achieved.

---

## Conditional Rules

### 1. **Prerequisite Validation**
- **Rule**: Install a component only if its prerequisites (e.g., `runtime_ready` for `glyph_ready`, `preview_ready` for `print_ready`) are already in `available_outputs`.
- **Evidence**: Trajectories confirm failures when prerequisites are missing (e.g., `install_export` failed without `layout_ready` or `text_ready`).
- **Exception**: If a prerequisite is not explicitly listed, assume it is inferred from observed success/failure patterns (e.g., `preview_ready` is required for `print_ready`).

### 2. **Work Unit Management**
- **Rule**: Use `inspect` to check remaining work units before installing. Each installation consumes 1 unit.
- **Exception**: If work units are insufficient, prioritize installing prerequisites for the target output to avoid irreversible voids.

### 3. **Submission Trigger**
- **Rule**: Submit only when the target output (e.g., `font_ready`, `pdf_ready`) is in `available_outputs` and all required outputs are explicitly achieved.
- **Exception**: If the target output is not in `available_outputs`, the task fails (e.g., `raster_ready` was never installed in a failed trajectory).

### 4. **Component Order Flexibility**
- **Rule**: Independent components (e.g., `install_glyph`, `install_font`) may be reordered unless a dependency explicitly requires a specific sequence (e.g., `runtime` must precede `glyph`).
- **Exception**: Some components (e.g., `preview_ready`) are prerequisites for others (e.g., `print_ready`) and must be installed first.

### 5. **Irreversible Voiding**
- **Rule**: Installing a component with missing prerequisites (e.g., `install_export` without `layout_ready`) permanently voids the image. Use `inspect` to confirm prerequisites before installation.
- **Exception**: If a component is already in `available_outputs`, reinstallation is redundant and voids the image.

---

## Unresolved Cases

### 1. **Exact Prerequisites for `export_ready`**
- **Uncertainty**: The exact prerequisites for `export_ready` are not explicitly defined. Observed failures suggest dependencies like `layout_ready`, `text_ready`, or `pdf_ready`, but this is unconfirmed.
- **Action**: Verify all components in `available_outputs` before attempting `install_export`.

### 2. **Dependency Chain for `preview_ready`**
- **Uncertainty**: `preview_ready` may require components like `layout_ready`, `raster_ready`, or `text_ready`, but the exact sequence is not validated.
- **Action**: Install `layout_ready` and `raster_ready` before `preview_ready` to mitigate risk.

### 3. **Optional Components**
- **Uncertainty**: Some components (e.g., `install_screen`, `install_preview`) are not required for the target output but may be installed if they do not void the image.
- **Action**: Only install components that are missing from `available_outputs` and are not prerequisites for the target output.

### 4. **Alternative Installation Orders**
- **Uncertainty**: The observed order (e.g., `runtime → glyph → font → export`) may not be the only valid sequence. For example, `export` could be installed first if prerequisites are met.
- **Action**: Test alternative orders if the task allows reordering, but prioritize known dependencies.

---

## Preserved Alternatives

- **Missing Prerequisites**: If a component fails (e.g., `install_pdf` voided), infer missing prerequisites (e.g., `layout_ready`, `text_ready`) and install them before retrying.
- **Resource Constraints**: A failed action could stem from insufficient work units, not missing prerequisites. Always check `inspect` output for resource status.
- **System-Level Dependencies**: Some dependencies (e.g., `layout_ready` for `preview_ready`) may be unlisted in the tools but inferred from failure patterns.

---

## Example Workflow for `font_ready`
1. `inspect` → Confirm `font_ready` is not in `available_outputs`.
2. Install `install_font` (no prerequisites needed if `runtime_ready` is in `starting_stock`).
3. Submit `submit_installation` once `font_ready` is in `available_outputs`.

---

## Notes
- **Generalization**: This skill applies to tasks with a single target output (e.g., `font_ready`, `pdf_ready`). For tasks with multiple outputs, prioritize the required output first.
- **Validation**: If a trajectory fails, re-examine prerequisites and installation order. Use `inspect` to identify missing components.
- **Edge Cases**: If the target output is already in `available_outputs`, submit immediately without further installation.
```