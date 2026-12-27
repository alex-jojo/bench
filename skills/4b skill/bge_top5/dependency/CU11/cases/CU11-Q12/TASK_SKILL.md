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

<trajectory_skill id="CU11-R12">


**Skill Output:**  
The trajectory demonstrates that installing the `preview_ready` component failed due to a missing prerequisite, as indicated by the `candidate_void` outcome. Observations confirm that `glyph_ready`, `font_ready`, `text_ready`, and `runtime_ready` were successfully installed, but `preview_ready` could not be achieved.  

**Supported Rules:**  
1. **Prerequisite Dependency:** Installing `preview_ready` requires components not explicitly listed in the available_outputs (e.g., `layout_ready` or `export_ready`), as the failure occurred despite installing `glyph`, `font`, and `text`.  
2. **Single-Use Installation:** Installing a component that is already ready or lacks prerequisites voids the image, as seen when `preview_ready` could not be completed.  

**Un tested Possibility:**  
The `preview_ready` installation might depend on an unstated component (e.g., `layout_ready` or `export_ready`) not included in the available_outputs, which could be resolved by installing additional components.  

**Evidence-Ruled-Out Case:**  
The failure to install `preview_ready` confirms that it cannot be achieved without its prerequisites, even when other components are installed. Alternative explanations (e.g., work unit exhaustion) are ruled out by the remaining work units (7 after the failed step).  

**Resolution Path:**  
To achieve `preview_ready`, the missing prerequisite must be identified and installed. The current trajectory ends due to the voided candidate, but future steps could involve installing additional components (e.g., `layout_ready` or `export_ready`) to satisfy dependencies.
</trajectory_skill>

<trajectory_skill id="CU11-R14">


**Provisional Skill:**  
The trajectory confirms that installing the `print_ready` component failed due to a missing prerequisite, as the installation was voided (`candidate_voided: true`). This establishes that **installing a component with an unmet prerequisite permanently voids the image** (per public rules).  

**Observed Conditions:**  
- The `print_ready` component was attempted but failed, with no subsequent actions.  
- The available outputs after step 4 included `font_ready`, `glyph_ready`, `layout_ready`, `runtime_ready`, and `text_ready` but not `print_ready`.  
- The `install_print` action was the last step, and its failure was attributed to a missing prerequisite.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Ruled-Out:** `print_ready` can be installed without its prerequisites (e.g., no additional components required). The failure confirms this is impossible.  
- **Untested:** The missing prerequisite could be a component not explicitly listed (e.g., `preview_ready` or `export_ready`), or a dependency not disclosed in the tool descriptions.  

**Unresolved Cases:**  
- The exact prerequisite for `print_ready` remains unidentified.  
- The `install_print` failure does not confirm whether the prerequisite was already installed (e.g., `runtime_ready` is already present) or if another component was missing.  

**Supported Rules:**  
1. **Installation Void Rule:** Installing a component with an unmet prerequisite voids the image.  
2. **Single-Use Installation:** Once a component is installed, it cannot be reinstalled.  

**Alternative Explanations Preserved:**  
- The failure could result from a tool-specific error (e.g., `install_print` is misconfigured).  
- The missing prerequisite might be a non-listed component or a hidden dependency.
</trajectory_skill>