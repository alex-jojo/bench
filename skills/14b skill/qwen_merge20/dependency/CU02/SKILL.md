

# Skill: Component Installation Dependency Chain for Export

## Application Procedure
1. **Inspect** available outputs and starting_stock to confirm which components are already ready.
2. **Install components in sequence** based on dependencies:
   - **Runtime** must be installed first (foundation for all components).
   - **Glyph**, **Font**, and **Text** must be installed after Runtime.
   - **Layout** and **PDF** require Glyph, Font, and Text.
   - **Export** requires Runtime, Glyph, Font, Text, Layout, and PDF.
3. **Reuse** completed outputs (e.g., `runtime_ready`) to avoid redundant installations.
4. **Submit** immediately when `export_ready` is achieved, avoiding unnecessary steps that risk voiding the image.

---

## Conditional Rules
| Component         | Prerequisites (if not already ready)                          | Notes |
|-------------------|---------------------------------------------------------------|-------|
| `runtime_ready`   | None (included in starting_stock)                             | Always available at start. |
| `glyph_ready`     | `runtime_ready`                                             | Required for Font, Text, Layout, Raster, Preview, Screen. |
| `font_ready`      | `runtime_ready`                                             | Required for Text, Layout, Preview, Screen. |
| `text_ready`      | `runtime_ready`, `glyph_ready`, `font_ready`                | Required for Layout, PDF, Preview, Screen. |
| `layout_ready`    | `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`  | Required for PDF, Preview, Screen. |
| `pdf_ready`       | `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready` | Required for Export. |
| `export_ready`    | `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `pdf_ready` | Final component; submission must occur after all are ready. |

---

## Unresolved Cases
- **Untested Dependencies**:  
  - Could `export_ready` be installed directly if only `runtime_ready` is present?  
  - Is `layout_ready` strictly required for `pdf_ready` or could it be bypassed?  
  - Could `preview_ready` depend on `export_ready` instead of `layout_ready`?  

- **Alternative Installation Orders**:  
  - Reordering independent components (e.g., `font_ready` before `glyph_ready`) may be valid if dependencies are met.  
  - The public rules allow reordering of "independent legal installations," but observed trajectories suggest a strict sequence for Export.  

- **Ruled-Out Cases**:  
  - Installing `export_ready` without `runtime_ready` voids the image.  
  - Installing `preview_ready` without `layout_ready` voids the image.  

---

## Key Constraints
- **Single-Use Installation**: Reinstalling a component or installing with missing prerequisites voids the image.  
- **Work Unit Management**: Install only the missing components for `export_ready`. Avoid speculative installations (e.g., `screen_ready`, `print_ready`) unless required.  
- **Submission Timing**: Submit immediately when `export_ready` is confirmed to avoid voiding the image via unrelated installations.  

---

## Example Workflow
1. **Inspect** confirms `runtime_ready` is present.  
2. Install `glyph_ready`, `font_ready`, and `text_ready` sequentially.  
3. Install `layout_ready`, then `pdf_ready`.  
4. Install `export_ready` (now all prerequisites are met).  
5. **Submit** to complete the order.  

**Note**: If `layout_ready` or `pdf_ready` is missing, inspect and install only those components before proceeding.