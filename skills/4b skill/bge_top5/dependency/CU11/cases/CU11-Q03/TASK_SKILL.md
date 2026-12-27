<trajectory_skill id="CU11-R06">


**Provisional Skill:**  
The trajectory confirms that installing `install_glyph` successfully produces `glyph_ready` (as required), while subsequent attempts to install `install_print` fail with a "missing_processing_prerequisite" error. This establishes that:  
- **Observed Conditions:** `glyph_ready` is definitively achieved through the first installation step, and `print_ready` is not in the available_outputs list after step 4, indicating it was either not installed or voided.  
- **Tested Rule:** Installing a component already ready voids the image (e.g., `print_ready` was not installed, so its failure is not due to pre-existing readiness).  
- **Untested Possibility:** The failure during `install_print` may stem from an unverified prerequisite (e.g., a dependency not explicitly listed in the tools or starting_stock).  
- **Alternative Explanation:** The error could result from a missing work unit or invalid tool usage, but the trajectory does not clarify this.  

**Applicability:**  
- **Confirmed:** `glyph_ready` is achievable via `install_glyph` without prerequisites.  
- **Unresolved:** The failure during `install_print` requires further investigation into its unlisted prerequisites.  

**Resolution Note:** Future tasks must prioritize verifying prerequisites for components like `print_ready` before installation.
</trajectory_skill>

<trajectory_skill id="CU11-R09">


**Provisional Skill:**  
The trajectory establishes that installing components in the sequence `install_runtime`, `install_glyph`, `install_font`, `install_layout`, and finally `install_pdf` reliably achieves the required output `pdf_ready` when all prerequisites are met. This sequence is validated by the successful progression of available outputs and the final submission acceptance.  

**Observed Conditions:**  
- Each installation step is successful and irreversible, with no voiding of the image.  
- The required output `pdf_ready` is achieved only after all preceding components (`runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`) are installed.  
- The submission is accepted when `pdf_ready` is present, confirming the fulfillment of the work order.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Installing `install_pdf` before `install_layout` or other components (e.g., `install_font` or `install_glyph`) might still work if prerequisites are met, but this is not confirmed by the trajectory.  
- **Ruled-Out:** Installing `install_pdf` without prior installation of `install_layout`, `install_font`, or `install_glyph` would void the image, as the trajectory explicitly shows these dependencies are required for success.  

**Alternative Explanations:**  
- The order of installations may be reordered legally (per rules) as long as dependencies are satisfied.  
- The trajectory’s success does not preclude other valid paths, but the evidence only confirms this specific sequence.  
- Work units and calls are managed efficiently, but the exact allocation is not detailed in the observations.
</trajectory_skill>

<trajectory_skill id="CU11-R10">


**Provisional Skill:**  
The installation of `pdf_ready` requires prerequisite components (e.g., `layout_ready` or `text_ready`) to be installed before attempting `install_pdf`. The trajectory confirms that `install_pdf` failed due to a missing prerequisite, even though `font_ready` and `glyph_ready` were successfully installed.  

**Observations Establish:**  
- `install_pdf` failed with a "missing processing prerequisite" error, ruling out its successful installation without fulfilling dependencies.  
- `font_ready` and `glyph_ready` were installed, but `pdf_ready` remains unmet, indicating dependencies beyond these components.  

**Untested Possibility vs. Ruled Out:**  
- **Ruled Out:** `install_pdf` can be installed independently of `font_ready` or `glyph_ready` (e.g., if `layout_ready` or `text_ready` were already present).  
- **Untested:** Whether `install_pdf` requires an unobserved component (e.g., `text_ready` or `screen_ready`) to be installed prior, as the trajectory does not confirm this.  

**Alternative Explanations:**  
- The failure could result from a misconfiguration in the prerequisite chain, not a missing component.  
- The `install_pdf` tool might have internal dependencies not explicitly tied to the `required_output` in the rules.  

**Rules Applied:**  
- Installation of a component voids the image if prerequisites are unmet (per "installation is single-use").  
- Only missing components for `required_output` (`pdf_ready`) should be installed (per "install only the missing components needed").
</trajectory_skill>

<trajectory_skill id="CU11-R11">


**Provisional Skill:**  
Install components in sequence starting with `install_runtime`, followed by `install_glyph`, `install_font`, `install_layout`, `install_pdf`, `install_screen`, and finally `install_preview` to achieve `preview_ready`. This sequence ensures all prerequisites are met without voiding the image, as each component is installed only when unready.  

**Observations Establish:**  
- Installing components in this order guarantees `preview_ready` is achieved with minimal calls.  
- Each installation step reduces work units and progresses toward the required output.  
- The submission step confirms success when all required outputs (including `preview_ready`) are ready.  

**Un-tested Possibility:**  
Could `install_preview` be installed first (before other components) without voiding the image? The trajectory does not test this, as the required output is `preview_ready`, but the sequence of installations may depend on implicit dependencies not explicitly stated.  

**Evidence Rules Out:**  
Installing a component that is already ready (e.g., `runtime_ready` before `install_runtime`) would void the image, but this did not occur in the trajectory. The sequence ensures no such errors.  

**Alternative Explanation:**  
The trajectory may implicitly assume that `preview_ready` requires prior installations (e.g., `install_runtime`, `install_layout`), but this is not explicitly stated in the rules. The skill preserves this ambiguity while aligning with the observed success.
</trajectory_skill>

<trajectory_skill id="CU11-R17">


**Provisional Skill: Screen Installation Sequence**  
The observations establish that installing components in the order **runtime**, **glyph**, **font**, **layout**, **pdf**, and finally **screen** achieves the required output **screen_ready**. Each installation step is successful, and the sequence ensures all intermediate components are available before screen is installed.  

**Rules Applicable**:  
1. **Component Dependency**: The required output **screen_ready** depends on prior installations of **runtime**, **glyph**, **font**, **layout**, and **pdf**.  
2. **Single-Use Installation**: Each component is installed once, as reinstallation is prohibited.  
3. **Submission Condition**: **submit_installation** is triggered only when all requested outputs (including **screen_ready**) are ready.  

**Unresolved Cases**:  
- **Alternative Paths**: The trajectory does not test whether **screen_ready** could be achieved without installing all prior components. However, the evidence rules out this possibility, as the required output is only achieved via the full sequence.  
- **Prerequisite Order**: The order of installations (e.g., **runtime** first) is inferred from the trajectory but not explicitly defined in the rules.  

**Alternative Explanations**:  
- **Screen Independence**: While the trajectory shows **screen_ready** is installed after other components, the rules do not explicitly state that these components are prerequisites. However, the success of the task supports the hypothesis that they are required.  
- **Work Unit Constraints**: The trajectory uses 5 work units (initial 11 → 5 remaining), but the rules do not specify how work units affect dependency resolution.  

**Supported Conclusion**: The correct sequence of installations is necessary to achieve **screen_ready**, and deviations (e.g., skipping components) would void the image.
</trajectory_skill>