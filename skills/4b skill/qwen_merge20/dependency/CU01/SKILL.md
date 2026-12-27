

```markdown
# Skill: Sequential Component Installation for Required Outputs

## Application Procedure

1. **Inspect Current State**  
   Use the `inspect` tool to check `available_outputs` and `remaining_resources`. Identify which components are already installed and which are missing.

2. **Determine Required Output**  
   Confirm the target output (e.g., `export_ready`, `font_ready`, `layout_ready`, etc.) from the task's `required_output`.

3. **Install Components in Specified Order**  
   Follow the dependency sequence for the required output. For example:
   - **`export_ready`**: Install `runtime`, `glyph`, `font`, `text`, `layout`, `pdf` in order.
   - **`font_ready`**: Install `runtime`, `glyph`, then `font`.
   - **`layout_ready`**: Install `runtime`, `glyph`, `font`, `text`, then `layout`.
   - **`text_ready`**: Install `runtime`, `glyph`, `font`, then `text`.
   - **`screen_ready`**: Install `runtime`, `glyph`, `font`, `text`, then `screen`.
   - **`pdf_ready`**: Install `runtime`, `glyph`, `font`, `text`, `layout`, then `pdf`.

4. **Recheck Availability**  
   After installing each component, verify that the output is added to `available_outputs` and that no prerequisites are missing.

5. **Submit When Ready**  
   Use `submit_installation` only when all requested outputs (e.g., `export_ready`, `font_ready`, etc.) are confirmed as ready in `available_outputs`.

---

## Conditional Rules

- **Prerequisite Enforcement**:  
  - Install a component **only if all its prerequisites are already installed**. If a prerequisite is missing, the installation will void the image and end the order.  
  - For example: `install_export` requires `layout_ready` to be installed before it can be used (as per CU01-R02).

- **Single-Use Installations**:  
  - Installing a component that is already ready (e.g., `runtime_ready` from `starting_stock`) voids the image.  
  - Reusing components not in `starting_stock` is not allowed (e.g., `install_preview` without `layout_ready`).

- **Order Dependency**:  
  - Components must be installed in the specified sequence. For example:  
    - `export_ready` requires `runtime`, `glyph`, `font`, `text`, `layout`, `pdf` in order.  
    - `screen_ready` requires `runtime`, `glyph`, `font`, `text`, then `screen`.

- **Submission Rules**:  
  - Submit only when **all required outputs** are ready.  
  - Submitting before all outputs are ready is invalid and voids the image.

---

## Supported Cases

- **Confirmed Sequences**:  
  - `font_ready` requires `runtime` → `glyph` → `font`.  
  - `layout_ready` requires `runtime` → `glyph` → `font` → `text` → `layout`.  
  - `text_ready` requires `runtime` → `glyph` → `font` → `text`.  
  - `screen_ready` requires `runtime` → `glyph` → `font` → `text` → `screen`.  
  - `export_ready` requires `runtime` → `glyph` → `font` → `text` → `layout` → `pdf`.

- **Prerequisite Exceptions**:  
  - `install_export` requires `layout_ready` to be installed (CU01-R02).  
  - `install_pdf` requires `layout_ready` and `text_ready` (CU01-R10).  
  - `install_preview` requires `layout_ready` (CU01-R08).

- **Reordered Installations**:  
  - Independent installations can be reordered (e.g., `install_runtime` first, then `install_glyph`, etc.), but dependencies must be met.

---

## Unresolved Cases

1. **Dependency Ambiguity**:  
   - Whether `layout_ready` is a hidden prerequisite for `export_ready` (CU01-R01, R02).  
   - Whether `layout_ready` is required for `pdf_ready` (CU01-R10, R16).

2. **Non-Sequential Installations**:  
   - Can `export_ready` be achieved by skipping `runtime` or `font` (CU01-R01)?  
   - Can `preview_ready` be installed without `layout_ready` (CU01-R08, R12)?

3. **Hidden Prerequisites**:  
   - The exact dependencies for `install_preview`, `install_pdf`, and `install_screen` are not fully documented (CU01-R08, R10, R18).

4. **Work Unit Constraints**:  
   - The trajectory shows `work_units` decreasing, but the exact impact of work units on installation success is unclear (CU01-R02, R04).

---

## Notes

- **Avoid Non-Essential Installations**:  
  Install only components required for the `required_output`. Installing unrelated components (e.g., `install_preview`, `install_pdf`) may void the image if prerequisites are unmet (CU01-R06, R19).

- **Failure Handling**:  
  - A failed installation (e.g., `install_pdf`) voids the image and ends the order, even if the required output is already ready (CU01-R04, R16).  
  - Use `inspect` to verify the state before attempting installations.

- **Submission Requirements**:  
  - Submit **only when all requested outputs are ready**. Submitting before this voids the image (CU01-R03, R07).

```