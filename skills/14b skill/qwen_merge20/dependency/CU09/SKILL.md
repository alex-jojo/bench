

```markdown
# Skill: Component Installation Dependency Management for CU09

## Application Procedure
1. **Inspect** the current `available_outputs` and `starting_stock` to confirm existing components.
2. **Identify required_output** (e.g., `export_ready`, `font_ready`, etc.) and determine its dependencies based on observed sequences.
3. **Install prerequisites** in a valid sequence, reusing existing outputs where possible. Prioritize foundational components like `runtime_ready` first.
4. **Validate each installation** step-by-step to avoid voiding the image. Use `inspect` to confirm prerequisites before installing dependent components.
5. **Submit** only when all required outputs are confirmed in `available_outputs`.

---

## Conditional Rules

### Core Dependencies
- **`export_ready`** requires:  
  `runtime_ready` → `glyph_ready` → `font_ready` → `layout_ready` → `pdf_ready` (observed sequence).  
  Skipping any of these may cause irreversible failure.

- **`font_ready`** requires:  
  `runtime_ready` and `glyph_ready` (must be installed in sequence).

- **`glyph_ready`** requires:  
  `runtime_ready` (must be installed first).

- **`layout_ready`** requires:  
  `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` (observed sequence).

- **`pdf_ready`** requires:  
  `runtime_ready`, `glyph_ready`, `font_ready`, and `layout_ready` (observed sequence).

- **`preview_ready`** requires:  
  `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `screen_ready` (observed sequence).

- **`print_ready`** requires:  
  `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`, and `raster_ready` (observed sequence).

- **`raster_ready`** requires:  
  `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready` (observed sequence).

- **`screen_ready`** requires:  
  `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` (observed sequence).

- **`text_ready`** requires:  
  `runtime_ready`, `glyph_ready`, and `font_ready` (must be installed in sequence).

---

## Unresolved Cases
- **Dependency Ambiguity**:  
  Some components (e.g., `export`, `print`, `raster`) may have untested prerequisites (e.g., `export` might depend on `screen` or `preview` in other scenarios). The exact dependencies are inferred from trajectories but not explicitly documented.

- **Optional Components**:  
  It is unclear if any listed dependencies are strictly required (e.g., could `font_ready` be skipped for `layout_ready` in some cases?).

- **Reordering Validity**:  
  While independent installations can be reordered, the observed sequences suggest that some dependencies are strict. Reordering may fail unless dependencies are explicitly validated.

- **Missing Prerequisites**:  
  Failed installations (e.g., `install_export` without `layout_ready`) void the image, but the exact missing prerequisites are not always confirmed (e.g., `print_ready` may depend on untested components like `export` or `raster`).

---

## Key Constraints
- **Single-use Installation**: Installing a component with missing prerequisites voids the image and ends the order.
- **Resource Efficiency**: Use the fewest calls by reusing existing outputs and avoiding speculative installations.
- **Submission Rule**: Submit only when all required outputs are confirmed in `available_outputs`.
- **Work Units**: Installations consume work units; prioritize critical dependencies to avoid wasting resources.
```

This skill synthesizes the observed dependencies, conditional rules, and unresolved cases from the 20 source skills. It emphasizes foundational components like `runtime_ready` and outlines a step-by-step procedure for managing dependencies while acknowledging unresolved ambiguities in the system's rules.