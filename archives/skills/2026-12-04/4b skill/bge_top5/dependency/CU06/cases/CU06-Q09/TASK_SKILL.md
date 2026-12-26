<trajectory_skill id="CU06-R01">


**Provisional Skill:**  
The trajectory establishes that the **Export component** (`export_ready`) must be installed **after** a sequence of prior installations (`runtime`, `glyph`, `font`, `text`, `layout`, `pdf`). This sequence is necessary for the Export component to be valid, even though the required output (`export_ready`) is explicitly stated. The skill highlights that **dependencies between components are implicitly enforced** through the order of installations, despite the common instruction to install only the missing components for the required output.  

**Observed Conditions:**  
- The Export component is installed **last** in the sequence, with all prior components (`runtime`, `glyph`, `font`, `text`, `layout`, `pdf`) already available.  
- The submission is successful (`publication_accepted`), confirming that `export_ready` is achieved.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could the Export component be installed **independently** (without prior installations)? The trajectory does not test this scenario.  
- **Ruled Out:** The Export component **cannot be installed without** the prior components, as the trajectory shows that all prior installations are required for the Export to be valid.  

**Alternative Explanations:**  
- The sequence of installations may be a result of **system constraints** (e.g., dependency chains not explicitly stated in the rules).  
- The order could be a **suboptimal path** (e.g., installing unnecessary components) but still valid due to the single-use installation rule.  

**Key Rule:**  
The trajectory confirms that **installation order matters** for component validity, even when the required output is explicitly stated. This overrides the instruction to install only the necessary components, implying hidden dependencies.
</trajectory_skill>

<trajectory_skill id="CU06-R02">


**Provisional Skill:**  
Installing the `export_ready` component requires a prerequisite that is not met in this trajectory, leading to a failed installation.  

**Observations Establish:**  
- The `install_export` action was attempted but failed with a `missing_processing_prerequisite` error.  
- After installing `glyph_ready` and `font_ready`, the available outputs include `glyph_ready`, `font_ready`, and `runtime_ready`, but `export_ready` remains uninstalled.  
- The system voided the candidate installation of `export_ready` due to a missing prerequisite, confirming that the installation cannot proceed without fulfilling additional conditions.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** The missing prerequisite could be a component (e.g., `layout_ready` or `pdf_ready`) not explicitly mentioned in the trajectory.  
- **Ruled-Out:** The failure is not due to an already installed component (e.g., `export_ready` was not present initially) but a missing dependency not identified in the observed steps.  

**Alternative Explanations:**  
- The prerequisite might be a hidden dependency not listed in the available outputs.  
- The failure could result from a system-level constraint (e.g., insufficient work units) rather than a missing component, though the trajectory shows work units were sufficient (11 initially, 8 remaining).  

**Applicability:**  
This rule applies to any `install_export` attempt where prerequisites are unmet, requiring further investigation into dependencies not explicitly tracked in the trajectory.
</trajectory_skill>

<trajectory_skill id="CU06-R04">


**Provisional Skill:**  
The trajectory confirms that installing `install_pdf` failed due to a missing prerequisite, despite `font_ready` being successfully achieved. The observed steps establish that `font_ready` is independently installable without relying on `pdf_ready` or other components like `text_ready` or `glyph_ready`. However, the failure to install `pdf` (due to an unlisted prerequisite) highlights an untested possibility: **whether `pdf_ready` requires a dependency not explicitly documented in the tool descriptions**.  

**Evidence rules out:**  
- `font_ready` is achievable independently (confirmed by step 2).  
- `pdf_ready` cannot be installed without a prerequisite (step 4 fails with `missing_processing_prerequisite`).  

**Unresolved case:**  
The failure to install `pdf` may stem from an undocumented dependency, but the task’s success (achieved `font_ready`) is not contingent on `pdf`. This leaves open the question of whether `pdf`’s installation requires a prerequisite not specified in the tool metadata.  

**Supported rules:**  
- Install only missing components needed for `required_output` (here, `font_ready`).  
- Installation of a component already ready or with missing prerequisites voids the image.  
- `submit_installation` is valid only when all requested outputs (e.g., `font_ready`) are ready.
</trajectory_skill>

<trajectory_skill id="CU06-R11">


**Provisional Skill:**  
The trajectory confirms that installing components in the order `install_runtime`, `install_glyph`, `install_font`, `install_screen`, and finally `install_preview` successfully achieves `preview_ready` when no initial outputs are available. This sequence aligns with the rule that independent installations may be reordered, and the required output is met via the `install_preview` tool.  

**Observed Conditions:**  
- All components (runtime, glyph, font, screen, preview) are installed sequentially, each time ensuring the prerequisite (component readiness) is met.  
- `preview_ready` is achieved after the final installation, validated by the `submit_installation` step.  

**Un-tested Possibility vs. Ruled-Out Case:**  
- **Un-tested:** Installing `install_preview` before `install_runtime` or other components might also work, as the rules permit reordering of independent installations.  
- **Ruled-Out:** Installing a component already in `available_outputs` (e.g., `runtime_ready` before `install_runtime`) would void the image, but this did not occur in the trajectory.  

**Alternative Explanations:**  
- The success depends on the specific order of installations, not inherent component dependencies.  
- The `submit_installation` step is valid only when all required outputs (e.g., `preview_ready`) are confirmed, which was met in this case.  

**Applicability:**  
This skill applies to work orders requiring `preview_ready` with no initial outputs, leveraging the allowed reordering of independent installations.
</trajectory_skill>

<trajectory_skill id="CU06-R13">


**Provisional Skill:**  
To achieve the required output `print_ready`, install the components in the sequence: `runtime`, `glyph`, `font`, `text`, `layout`, `raster`, and finally `print`. This sequence ensures all prerequisites are met, allowing the final submission.  

**Observations Establish:**  
- Each component installation in the trajectory is successful (`processing_completed` status).  
- `print_ready` becomes available after installing `print` (step 7).  
- The submission step (step 8) confirms all requested outputs are ready, ending the work order.  

**Un-tested Possibility vs. Ruled Out:**  
- **Un-tested:** Could installing fewer components (e.g., skipping `runtime` or `font`) still achieve `print_ready`?  
- **Ruled Out:** The trajectory shows that all components in the sequence are necessary for success. Skipping any would void the image (per rules), as installation of a ready component or missing prerequisite permanently ends the order.  

**Alternative Explanations:**  
- The required output `print_ready` may depend on implicit dependencies (e.g., `runtime` for system stability).  
- The sequence of installations could be reordered legally, but the trajectory’s success suggests this specific order is validated.  

**Rules Applied:**  
- Install only missing components needed for `required_output` (`print_ready`).  
- Single-use installations: Reinstalling a ready component voids the image.  
- Submit when all requested outputs are ready.
</trajectory_skill>