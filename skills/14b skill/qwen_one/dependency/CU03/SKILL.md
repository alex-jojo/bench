

### Reusable Skill: Component Installation Order and Dependency Resolution

**Supported Rules:**
1. **Runtime as a Prerequisite:**  
   - *Rule:* `install_runtime` must be executed first if not already present in `starting_stock`.  
   - *Evidence:* All successful trajectories (e.g., CU03-R01, CU03-R03, CU03-R05) began with `install_runtime` when `starting_stock` lacked it.  
   - *Counterexample:* CU03-R02 and CU03-R04 started with `install_glyph` but still required `install_runtime` to be present in `starting_stock` for success.

2. **Sequential Layering of Dependencies:**  
   - *Rule:* Install components in the order: `runtime → glyph → font → text → layout → pdf → export` (for Export delivery).  
   - *Evidence:* CU03-R01 (Export success) and CU03-R09 (PDF success) followed this sequence.  
   - *Counterexample:* CU03-R02 failed when `install_export` was attempted before `layout` and `pdf`.

3. **Component-Specific Prerequisites:**  
   - *Rule:* Certain components require prior installations:  
     - `export_ready` requires `pdf_ready`, `layout_ready`, and `text_ready`.  
     - `preview_ready` requires `raster_ready` and `screen_ready` (CU03-R11).  
     - `print_ready` requires `raster_ready` (CU03-R13).  
   - *Evidence:* Failed trajectories (e.g., CU03-R04, CU03-R12) attempted components without their prerequisites.  
   - *Unresolved Alternative:* Some dependencies (e.g., `glyph_ready` vs. `font_ready`) are independent but often installed in sequence.

4. **Inspection for Pre-Existing Components:**  
   - *Rule:* Use `inspect` to confirm pre-existing components (e.g., `runtime_ready` in CU03-R02) to avoid redundant installations.  
   - *Evidence:* CU03-R02 and CU03-R04 used `inspect` to validate `runtime_ready` before proceeding.

**Applicability:**  
- This skill applies to any work order requiring component installation where dependencies are strictly ordered.  
- **Unresolved Cases:**  
  - No explicit rule defines dependencies between `glyph_ready` and `font_ready` (they are often installed together but not strictly ordered).  
  - The exact prerequisites for `layout_ready` and `raster_ready` are inferred from failures but not explicitly documented in tool descriptions.  

**Action Plan:**  
1. Use `inspect` to verify `starting_stock`.  
2. Install `runtime` if missing.  
3. Proceed with `glyph`, `font`, `text`, and other foundational components in sequence.  
4. Install target components (e.g., `export`, `pdf`, `preview`) only after their prerequisites are met.  
5. Submit once all required outputs are confirmed in `available_outputs`.  

**Key Constraint:** Installing a component without its prerequisites voids the image. Prioritize dependency resolution over reordering independent steps.