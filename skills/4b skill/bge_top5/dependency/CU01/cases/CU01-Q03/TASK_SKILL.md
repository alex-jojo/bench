<trajectory_skill id="CU01-R07">


**Provisional Skill:**  
Installing the required components in sequence (runtime, glyph, font, text, layout) ensures the successful submission of the work order when the target output is `layout_ready`.  

**Observations Establish:**  
- Each installation step (`install_runtime`, `install_glyph`, etc.) is successful and does not void the image.  
- The final `submit_installation` is accepted, confirming all required outputs (`layout_ready`) are present.  
- The initial state has no ready components, and the required output is achieved through sequential installation.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could alternative component orders (e.g., installing `install_layout` before `install_text`) still achieve the target? The evidence does not test this, as the trajectory followed a specific sequence.  
- **Ruled-Out:** Installing a component already ready (e.g., `runtime_ready` again) would void the image, but this did not occur here.  

**Alternative Explanations:**  
- The success depends on the correct sequence of installations, not just the presence of `layout_ready`.  
- The supplier-locked nature of components ensures no duplicates, but the trajectory confirms all required components are installed once.  

**Applicability:**  
This skill applies to work orders requiring `layout_ready` as the target output, assuming sequential installation of prerequisite components is valid. However, the rules allow reordering of independent installations, so this is not an absolute rule.
</trajectory_skill>

<trajectory_skill id="CU01-R09">


**Provisional Skill:**  
To achieve the required output `pdf_ready`, install the components in sequence: `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, and finally `install_pdf`. This order ensures all prerequisites are met, as each subsequent installation builds on the previous ones.  

**Observations Establish:**  
- The trajectory confirms that installing components in this specific order (runtime → glyph → font → text → layout → pdf) successfully produces `pdf_ready` without voiding the image.  
- Each installation step is valid, with no irreversible failures, and the required output is achieved after the final `install_pdf` action.  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Installing `install_pdf` **before** installing `install_layout` or other prerequisites (e.g., `install_text`) might still work if the system implicitly treats `pdf_ready` as independent. However, the trajectory does not test this scenario.  
- **Ruled Out:** Installing `install_pdf` without prior installations (e.g., skipping `install_runtime` or `install_glyph`) would void the image, as the system enforces single-use installations with prerequisites.  

**Alternative Explanations:**  
- The order of installations may not be strictly required, as the rules allow reordering of independent installations. The trajectory’s success could be coincidental or tied to the specific dependencies of `pdf_ready` in this context.  
- The `pdf_ready` output might depend on a hidden prerequisite not explicitly listed in the tools, but the evidence only confirms the observed sequence.  

**Key Rule:**  
Install components in a sequence that ensures all prerequisites for `pdf_ready` are met, but reordering independent installations is permitted.
</trajectory_skill>

<trajectory_skill id="CU01-R13">


**Provisional Skill:**  
To achieve `print_ready`, install the components in the sequence: `install_runtime`, `install_glyph`, `install_raster`, then `install_print`. This sequence ensures all prerequisites for `print_ready` are met, as observed in the trajectory.  

**Observations:**  
- The trajectory confirms that installing `runtime`, `glyph`, `raster`, and `print` in this order leads to `print_ready` being available.  
- Each installation step reduces work units and adds the respective output to `available_outputs`, validating the necessity of each component.  
- The final `submit_installation` action succeeds when all required outputs are ready, aligning with the rule to submit only when requested outputs are fulfilled.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The observed sequence of installations directly results in `print_ready` being achieved.  
- **Untested:** Alternative installation orders (e.g., `install_glyph` before `install_runtime`) are not ruled out. The evidence does not confirm or deny whether such reordering would also work, as the trajectory only shows one valid path.  

**Alternative Explanations:**  
- The dependency chain for `print_ready` might implicitly require `runtime`, `glyph`, and `raster`, but the trajectory does not explicitly state these dependencies.  
- The success of the submission could depend on the availability of work units and the order of installations, which the trajectory confirms but does not explicitly define as rules.  

**Rules Preserved:**  
- Install only missing components needed for `required_output` (`print_ready`).  
- Submit when all requested outputs are ready.  
- Installation is single-use; reinstalling a component voids the image.
</trajectory_skill>

<trajectory_skill id="CU01-R14">


**Provisional Skill:**  
The trajectory demonstrates that installing non-essential components (e.g., `install_export`) can trigger failures due to missing prerequisites, even if the required output (`print_ready`) is not directly addressed. The observations confirm that `print_ready` was not achieved, as the required component (`print`) was never installed.  

**Observed Conditions:**  
- `runtime_ready` was pre-installed.  
- `glyph_ready`, `raster_ready`, `font_ready`, and `text_ready` were successfully installed.  
- `install_export` failed with a `missing_processing_prerequisite` error, indicating a dependency not met.  
- The required output `print_ready` was never installed, leading to task failure.  

**Distinguished Possibilities:**  
- **Rules Out:** Installing `export_ready` is unnecessary for achieving `print_ready`, as the required output depends on `print` (not `export`).  
- **Untested:** Whether other components (e.g., `install_layout`, `install_pdf`) could indirectly enable `print_ready` without explicitly installing `print`.  

**Alternative Explanations:**  
- The failure could result from a missing prerequisite for `install_export` (e.g., `layout_ready` or `pdf_ready`), but the trajectory does not confirm this.  
- The task failure may also stem from a misalignment between the required output (`print_ready`) and the installed components, as `print` was never explicitly installed.  

**Key Takeaway:**  
The required output `print_ready` depends on installing the `print` component, not other exports. Installing non-essential components risks voiding the work order due to unmet prerequisites.
</trajectory_skill>

<trajectory_skill id="CU01-R15">


**Provisional Skill:**  
To achieve `raster_ready`, install `runtime_ready`, `glyph_ready`, and `raster_ready` in sequence. This sequence ensures the required output is fulfilled with minimal calls, leveraging reusable components and adhering to single-use installation rules.  

**Observations Establish:**  
- Installing `runtime_ready` first (step 1) confirms it is a prerequisite for subsequent installations.  
- `glyph_ready` (step 2) is installed next, suggesting it is a dependency for `raster_ready` (step 3).  
- `raster_ready` (step 3) is successfully installed, fulfilling the required output.  
- Submission (step 4) occurs only after all three components are ready, aligning with the rule to submit when all requested outputs are complete.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `raster_ready` be achieved without installing `runtime_ready` or `glyph_ready`? The trajectory does not explore this, so it remains unverified.  
- **Ruled Out:** Installing `raster_ready` before `runtime_ready` or `glyph_ready` would violate the single-use rule (as `raster_ready` is not yet ready), leading to a voided image.  

**Alternative Explanations:**  
- The order of installations (runtime → glyph → raster) may be a coincidence or reflect hidden dependencies not explicitly stated in the rules.  
- Other components (e.g., `font_ready`, `pdf_ready`) could theoretically be installed in parallel, but the trajectory prioritizes the required output.  

**Supported Rules:**  
- Install only missing components needed for the required output.  
- Submit when all requested outputs are ready.  
- Installation is single-use; reinstalling a ready component voids the image.  

**Unresolved Cases:**  
- Whether `runtime_ready` or `glyph_ready` are strictly prerequisites for `raster_ready` (not explicitly stated in the rules).  
- Whether alternative sequences (e.g., `glyph_ready` → `runtime_ready` → `raster_ready`) would also work.
</trajectory_skill>