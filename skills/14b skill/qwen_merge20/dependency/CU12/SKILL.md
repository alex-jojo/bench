

# **Component Installation and Prerequisite Dependency Skill (CU12)**

## **Application Procedure**

1. **Inspect** available outputs and remaining resources using `inspect` to confirm which components are already ready (from `starting_stock`) and which prerequisites are unmet.
2. **Install components in dependency order**:
   - **Runtime** is a foundational prerequisite for all components.
   - **Glyph** must be installed before **Font**, **Text**, **Layout**, **PDF**, **Print**, **Raster**, or **Screen**.
   - **Font** is required for **Text**, **Layout**, **PDF**, **Print**, **Raster**, and **Screen**.
   - **Text** is a prerequisite for **Layout**, **Print**, **Raster**, and **Screen**.
   - **Layout** is required for **PDF** and **Print**.
   - **Raster** is a prerequisite for **Print** and **Screen**.
   - **PDF** is required for **Export**.
   - **Export** may require **Layout** or **PDF** (unconfirmed, but observed in some cases).
   - **Preview** likely requires **Raster** or **Export** (unconfirmed, but failed in observed attempts without these).
   - **Screen** may require **Preview** or **Raster** (unconfirmed, but failed in observed attempts without these).
3. **Avoid voiding the image**:
   - Never install a component without confirming all its prerequisites are met via `inspect`.
   - Submit only when all required outputs (e.g., `export_ready`, `print_ready`, `screen_ready`) are confirmed in `available_outputs`.
4. **Submit** using `submit_installation` when all requested outputs are ready.

---

## **Conditional Rules**

### **Core Dependency Chains**
- **Export**:
  ```
  runtime_ready → glyph_ready → font_ready → layout_ready → pdf_ready → export_ready
  ```
- **Print**:
  ```
  runtime_ready → glyph_ready → font_ready → text_ready → raster_ready → print_ready
  ```
- **Screen**:
  ```
  runtime_ready → glyph_ready → font_ready → text_ready → raster_ready → [preview_ready] → screen_ready
  ```
  *(Note: `preview_ready` is unconfirmed as a prerequisite for `screen_ready` in this instance.)*

- **Layout**:
  ```
  runtime_ready → glyph_ready → font_ready → layout_ready
  ```

- **Raster**:
  ```
  runtime_ready → glyph_ready → font_ready → text_ready → raster_ready
  ```

- **Font**:
  ```
  runtime_ready → glyph_ready → font_ready
  ```

- **Text**:
  ```
  runtime_ready → glyph_ready → font_ready → text_ready
  ```

### **Prerequisite Validation**
- **Runtime** is always a prerequisite for all components unless already present in `starting_stock`.
- **Glyph** must be installed before **Font**, **Text**, **Layout**, **PDF**, **Print**, **Raster**, or **Screen**.
- **Font** must be installed before **Text**, **Layout**, **PDF**, **Print**, **Raster**, or **Screen**.
- **Text** must be installed before **Layout**, **Print**, **Raster**, or **Screen**.
- **Layout** must be installed before **PDF** or **Print**.
- **Raster** must be installed before **Print** or **Screen**.
- **PDF** must be installed before **Export**.
- **Preview** (if required) likely depends on **Raster** or **Export** (unconfirmed).
- **Screen** (if required) likely depends on **Raster** and possibly **Preview** (unconfirmed).

---

## **Unresolved Cases**

1. **Preview Dependency**:
   - The exact prerequisite for `preview_ready` is unconfirmed. It may require **Raster**, **Export**, **Layout**, or another untested component.
   - No evidence confirms whether `preview_ready` can be installed independently of **Raster** or **Export**.

2. **Screen Dependency**:
   - The requirement for **Preview** as a prerequisite for `screen_ready` is unconfirmed. It may depend on **Raster**, **Export**, or **Layout** instead.
   - Alternative paths (e.g., installing **Screen** without **Preview**) remain untested.

3. **Alternative Installation Orders**:
   - The strict sequence `Runtime → Glyph → Font → Text → Raster` may be flexible. For example, could **Font** be installed before **Glyph** in some cases? The evidence does not rule this out.

4. **Optional Components**:
   - Some components (e.g., **Layout** for **Print**, **Export** for **Preview**) may not be strictly required in all scenarios. Their necessity depends on the required output.

---

## **Preserved Alternatives**

- **Reordering Independent Components**: Legal installations (e.g., `install_font` and `install_layout`) may be reordered if dependencies are met.
- **Minimal Installation Paths**: Some components (e.g., **Raster** or **Text**) may not require all prior components in all cases.
- **Unconfirmed Dependencies**: The dependency graph for **Preview** and **Screen** is incomplete. Future tasks should test these explicitly.

---

## **Critical Constraints**

- **Image Voiding**: Installing a component without its prerequisites voids the image and ends the order. Always confirm prerequisites with `inspect` before installation.
- **Work Unit Efficiency**: Use the fewest calls by reusing existing outputs and installing only missing components.
- **Submission Timing**: Submit only when all requested outputs are confirmed in `available_outputs`. Submitting prematurely risks failure.

---

## **Example Workflow for Export**

1. **Inspect** to confirm `runtime_ready` is present.
2. Install `install_glyph` → `glyph_ready`.
3. Install `install_font` → `font_ready`.
4. Install `install_layout` → `layout_ready`.
5. Install `install_pdf` → `pdf_ready`.
6. Install `install_export` → `export_ready`.
7. **Submit** when `export_ready` is confirmed.

---

## **Summary**

This skill synthesizes observed dependencies and unresolved cases from 20 provisional rules. It emphasizes strict prerequisite validation, efficient installation sequences, and cautious handling of unconfirmed dependencies (e.g., **Preview**, **Screen**). Future tasks should prioritize inspecting available outputs and testing alternative dependency paths where uncertainty exists.