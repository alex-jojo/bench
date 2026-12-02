

```markdown
# Skill: Component Installation for Target Output Delivery

## Application Procedure

1. **Inspect Initial State**  
   Use `inspect` to verify `starting_stock` and confirm available outputs. Identify required output (e.g., `export_ready`, `font_ready`, etc.) from the task.

2. **Install Prerequisites in Sequence**  
   Follow the dependency chain for the target output:  
   - **Runtime → Glyph → Font → Layout → PDF → Export** (for `export_ready`)  
   - **Runtime → Glyph → Font → Text** (for `text_ready`)  
   - **Runtime → Glyph → Font → Layout → PDF → Raster** (for `raster_ready`)  
   - **Runtime → Glyph → Font → Layout → PDF → Screen** (for `screen_ready`)  
   - **Runtime → Glyph → Font → Layout → PDF → Preview** (for `preview_ready`)  
   - **Runtime → Glyph → Font → Text → Raster → Print** (for `print_ready`)  

3. **Verify Prerequisites Before Installation**  
   Use `inspect` before installing any component to confirm all prerequisites are met. Avoid installing components with unverified dependencies (e.g., `print_ready` may require `export_ready` or `raster_ready`).

4. **Submit Immediately Upon Completion**  
   Once the required output is confirmed in `available_outputs`, use `submit_installation` to end the task. Avoid installing unrelated components after submission to prevent irreversible failure.

---

## Conditional Rules

### Mandatory Dependencies
- **Runtime** is a prerequisite for all components except those explicitly stated as independent (e.g., `glyph_ready` in some cases).  
- **Glyph** must be installed before **Font**, **Layout**, **PDF**, **Raster**, or **Screen**.  
- **Font** must be installed before **Layout**, **PDF**, **Raster**, **Screen**, or **Preview**.  
- **Layout** is required for **PDF**, **Screen**, **Preview**, and **Export**.  
- **PDF** is required for **Screen**, **Preview**, and **Export**.  
- **Raster** is required for **Print** and **Screen**.  
- **Text** is required for **Raster** and **Print**.  

### Resource Management
- Each installation consumes 1 work unit. Use `inspect` to verify remaining units before installing.  
- Submit immediately after achieving the required output to avoid wasting work units on unnecessary installations.  

### Failure Handling
- If an installation fails with a `missing_processing_prerequisite`, inspect available outputs to identify the missing component.  
- Reinstalling a component already present in `available_outputs` voids the image.  

---

## Unresolved Cases

### Ambiguous Dependencies
- **Layout** and **PDF** may have hidden dependencies (e.g., `export_ready`, `raster_ready`) not confirmed by the evidence.  
- **Print** and **Preview** may require untested components (e.g., `export_ready`, `screen_ready`) beyond the observed sequences.  
- The role of **Text** in dependency chains (e.g., for **Raster** or **Print**) remains unproven.  

### Order Flexibility
- Independent components (e.g., `font_ready` and `glyph_ready`) may be reordered if dependencies are met, but this is untested.  
- Skipping components in the sequence (e.g., omitting **Layout** for **Export**) may work if prerequisites are already present, but this is not confirmed.  

### Exceptions
- **Glyph** may be installed directly from `starting_stock` if `runtime_ready` is already present.  
- **Font** may not strictly require **Glyph** if `starting_stock` includes both.  
- **Export** may not require **PDF** in some configurations, but this is unverified.  

---

## Key Constraints

- **Irreversible Actions:** Installing a component with unmet prerequisites or reinstalling a ready component voids the image.  
- **Minimal Calls:** Use the fewest installations and submissions. Submit immediately after achieving the required output.  
- **No Universal Rules:** Single-example trajectories do not confirm dependencies; always validate with `inspect` before installation.  
```