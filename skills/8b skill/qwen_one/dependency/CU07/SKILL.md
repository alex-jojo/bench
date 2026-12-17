

### Skill: Component Installation Sequence with Prerequisite Dependencies

**Supported Rules:**
1. **Prerequisite Order:** Components must be installed in the sequence: `runtime → glyph → font → text → layout → raster → pdf → export → screen → preview → print`. Each subsequent component depends on all prior ones in this chain.
2. **Check Availability:** Before installing a component, verify if its prerequisites are already present in `available_outputs`. If not, install them in the sequence.
3. **Independent Reordering:** If a component is already available in `starting_stock`, skip it but ensure all required dependencies are met before proceeding.
4. **Submission Condition:** Submit only when the required output is present in `available_outputs` and all prerequisites are satisfied.

**Applicability:**
- **Success Cases (e.g., CU07-R01, CU07-R03, CU07-R05):** Follow the sequence strictly, ensuring all prerequisites are installed before the target component.
- **Failure Cases (e.g., CU07-R02, CU07-R04):** Attempted to install the target component (`export`, `pdf`, etc.) without completing the prerequisite chain, leading to `missing_processing_prerequisite`.

**Unresolved Cases:**
- **Variability in Starting Stock:** If starting stock includes partial prerequisites (e.g., `runtime` and `glyph`), the sequence must still be followed for other components. However, the exact dependencies for components like `preview` or `print` may differ slightly (e.g., `preview` requires `layout` and `screen` in some cases).
- **Optional Components:** Some components (e.g., `screen`, `preview`) may have additional dependencies not explicitly covered in the sequence, requiring further inspection.

**Example Workflow:**
1. Inspect `available_outputs` to identify missing prerequisites.
2. Install `runtime` first (always required).
3. Proceed sequentially through `glyph`, `font`, `text`, etc., ensuring each is installed before the next.
4. Submit when the required output is present and all dependencies are satisfied.

This skill ensures minimal calls by reusing existing outputs and avoiding invalid installations, aligning with the goal of completing work orders efficiently.