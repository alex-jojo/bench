<trajectory_skill id="CU12-R01">


**Provisional Skill:**  
The required output `export_ready` is achieved by installing the components in the sequence: `install_runtime`, `install_glyph`, `install_font`, `install_layout`, `install_pdf`, and finally `install_export`. This sequence ensures all prerequisites for `export_ready` are met, as confirmed by the trajectory’s successful outcome.  

**Observations Establish:**  
- Installing components in this order (runtime → glyph → font → layout → pdf → export) leads to the successful submission of `export_ready`.  
- Each installation step consumes one work unit and adds the newly installed component to `available_outputs`.  
- The final `submit_installation` confirms all requested outputs are ready.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Alternative sequences (e.g., installing `install_pdf` before `install_layout`) could also satisfy dependencies, but the trajectory only tests one valid path.  
- **Ruled-Out:** Installing `install_export` without prior installations of `runtime`, `glyph`, `font`, `layout`, or `pdf` would fail, as the trajectory’s failed attempts (not shown) would void the image.  

**Alternative Explanations:**  
- The dependency chain for `export_ready` is not explicitly defined in the rules but is inferred from the trajectory’s success.  
- Work units and remaining calls decrease predictably with each installation, aligning with the "single-use" constraint.
</trajectory_skill>

<trajectory_skill id="CU12-R04">


**Skill Output:**  
The trajectory demonstrates that the required output `font_ready` was successfully achieved in step 2, as confirmed by the available outputs `["font_ready", "glyph_ready", "runtime_ready"]` after installing the `font` component. However, the work order ended in step 4 due to a failed installation of `install_pdf`, which was voided for "missing_processing_prerequisite."  

**Observed Rules:**  
1. **Installation Prerequisites:** Installing a component (e.g., `install_pdf`) fails if its prerequisites are unmet, even if other components (e.g., `font_ready`) are already ready.  
2. **Submission Timing:** The work order should be submitted once the required output (`font_ready`) is achieved, but the system continued installing unrelated components, leading to a failure.  

**Unresolved Cases:**  
- The failure to install `pdf_ready` was not tied to the required output (`font_ready`), suggesting a possible misalignment between the work order's goals and the installation sequence.  
- The system's rule that "installation is single-use" may have voided the image when `install_pdf` failed, even though `font_ready` was already achieved.  

**Tested Possibility:**  
The evidence rules out the possibility that `font_ready` could have been achieved without installing `glyph_ready` or `runtime_ready`, as these were explicitly present in the available outputs after step 2.  

**Untested Possibility:**  
The system might allow submitting the work order earlier (after `font_ready` is installed) without completing all optional installations, but this was not tested in the trajectory.
</trajectory_skill>

<trajectory_skill id="CU12-R08">


**Provisional Skill:**  
The trajectory establishes that installing the `install_preview` tool failed due to a missing prerequisite, voiding the candidate and ending the work order. This confirms that **installing a component with unmet prerequisites permanently voids the image** (per the public rules).  

**Observed Conditions:**  
- `layout_ready` was successfully installed (step 4), fulfilling the required output.  
- `install_preview` failed in step 6, with the reason `missing_processing_prerequisite`, indicating a prerequisite for `preview_ready` was unmet.  
- `runtime_ready` was pre-existing in starting_stock, but no other preconditions for `preview_ready` are explicitly documented in the trajectory.  

**Un-tested Possibility vs. Ruled-Out Case:**  
- **Ruled out:** `preview_ready` requires a prerequisite not listed in the available_outputs (e.g., `install_raster` or `install_text`), as the failure occurred during installation, not due to an already-ready component.  
- **Un-tested:** The exact missing prerequisite for `preview_ready` remains unresolved (e.g., `install_layout` or another component not explicitly tied to `preview_ready` in the rules).  

**Alternative Explanations:**  
- The failure could stem from a system-level dependency (e.g., work units or release candidates) rather than a component-specific prerequisite, though the trajectory attributes it to `missing_processing_prerequisite`.  
- The `install_preview` step might have been reordered or dependent on an unobserved prerequisite not tracked in the available_outputs.  

**Supported Rule:**  
- **"Installation is single-use; installing a component with missing prerequisites voids the image."** (Confirmed by step 6's `candidate_voided` status).  

**Unresolved Case:**  
- The specific prerequisite for `preview_ready` remains unidentified, as no explicit dependency is documented in the tools or trajectory.
</trajectory_skill>

<trajectory_skill id="CU12-R11">


**Provisional Skill:**  
The trajectory establishes that installing the `preview_ready` component requires prior installation of multiple other components (e.g., `runtime_ready`, `glyph_ready`, `font_ready`, etc.), even though the required output is explicitly `preview_ready`. This suggests a dependency chain not explicitly stated in the common instructions, where `preview_ready` depends on intermediate components.  

**Observed Conditions:**  
- The required output (`preview_ready`) is achieved only after installing 7 other components.  
- Each installation step is successful, and the system allows reordering of independent installations.  
- The final submission confirms `preview_ready` as the only requested output, but intermediate components are installed regardless.  

**Un-tested Possibility vs. Ruled Out:**  
- **Untested:** Could `preview_ready` be installed independently without prior components? The trajectory shows it is not, but a single case cannot confirm this as a universal rule.  
- **Ruled Out:** Installing `preview_ready` without prior components would void the image (per rules), but the trajectory’s success implies dependencies are implicitly required.  

**Alternative Explanations:**  
- The required output may have implicit dependencies not specified in the common instructions.  
- The system allows reordering of independent installations, but the trajectory’s success depends on installing components in a specific sequence.  
- The `required_output` might have been misinterpreted, but the trajectory’s outcome confirms `preview_ready` is the sole target.
</trajectory_skill>

<trajectory_skill id="CU12-R12">


**Provisional Skill:**  
The installation of `preview_ready` requires the `layout_ready` component to be installed first. The observed failure of `install_preview` in the trajectory confirms that `layout_ready` was missing, as the system flagged a "missing processing prerequisite." This establishes that `layout_ready` is a necessary dependency for `preview_ready`, though the exact reason for this dependency is not explicitly stated in the rules.  

**Observed Conditions:**  
- The starting stock included `runtime_ready`.  
- `glyph_ready`, `font_ready`, and `text_ready` were installed before attempting `preview_ready`.  
- The `install_preview` action failed due to a missing prerequisite (`layout_ready`), leading to the task's termination.  

**Untested Possibility vs. Evidence:**  
- **Untested:** The system might not require `layout_ready` for `preview_ready`, but the observed failure rules out this possibility.  
- **Evidence-Ruled Out:** `preview_ready` cannot be installed without `layout_ready` (as the action was voided, and no alternative explanation for the failure is provided).  

**Alternative Explanations:**  
- The failure could stem from a misinterpretation of dependencies, but the trajectory's feedback explicitly ties the failure to a missing prerequisite.  
- No other components (e.g., `font_ready`, `text_ready`) are explicitly required for `preview_ready` based on the evidence.  

**Rules Applicable:**  
- Install only missing components needed for `required_output` (`preview_ready`).  
- Installing a component with missing prerequisites voids the image.  
- `install_preview` produces `preview_ready` but requires `layout_ready` to be installed first.
</trajectory_skill>