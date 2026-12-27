<trajectory_skill id="CU01-R01">


### Provisional Skill:  
**Export Ready Requires Sequential Installation of Dependent Components**  

**Observations Establish:**  
- The trajectory confirms that `export_ready` is achieved only after installing a sequence of components (`runtime`, `glyph`, `font`, `text`, `layout`, `pdf`) in a specific order.  
- Each installation step reduces work units and increases available outputs, with `export_ready` being the final output.  
- The required output (`export_ready`) is only validated after all prior components are installed, suggesting dependencies beyond the explicit target.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** `export_ready` can be installed without prior components (e.g., skipping `runtime` or `font`). The trajectory explicitly installs all prerequisites before `export`, making this scenario invalid under the rules.  
- **Untested:** Could `export_ready` be achieved by installing non-sequential components (e.g., `install_export` first, then others)? The trajectory does not test this, so it remains unverified.  

**Alternative Explanations:**  
- The required output might be `export_ready`, but the trajectory’s success depends on a hidden dependency chain (e.g., `runtime` is a prerequisite for `export`, even if not explicitly stated).  
- The "required_output" could be a misstatement, and the actual goal involves multiple components, not just `export_ready`.  

**Rules Preserved:**  
- Install only missing components needed for the required output.  
- Installation is single-use; voiding the image if prerequisites are missing.  
- Submit when all requested outputs are ready.  

**Unresolved Cases:**  
- Whether `export_ready` is isolated or part of a larger set of required outputs.  
- Whether non-sequential installations (e.g., `install_export` first) would still yield `export_ready`.
</trajectory_skill>

<trajectory_skill id="CU01-R02">


### Skill Output

**Provisional Skill:**  
The installation of `export_ready` requires the presence of `layout_ready` as a prerequisite. The observed failure to install `export` (step 4) was due to a missing prerequisite, not an error in the tool itself.  

**Observed Conditions:**  
- The initial state included `runtime_ready` (from `starting_stock`).  
- `glyph_ready` and `raster_ready` were installed (steps 1–3).  
- `export_ready` could not be installed (step 4) because the required prerequisite (`layout_ready`) was absent.  

**Tested vs. Untested Possibilities:**  
- **Rules out:** `export_ready` cannot be installed without `layout_ready` (as the attempt failed with `missing_processing_prerequisite`).  
- **Untested:** Whether `export_ready` can be installed independently of `layout_ready` (no evidence confirms or denies this).  

**Alternative Explanations:**  
- The failure might have been due to a tool-specific constraint (e.g., `install_export` requires `layout_ready` to be installed first, as per unobserved rules).  
- The `candidate_void` error could also result from insufficient work units (though `work_units` decreased from 11 to 8, which is plausible).  

**Supported Rule:**  
`install_export` is only valid if `layout_ready` is already available in `available_outputs`.  

**Unresolved Case:**  
The dependency chain for `export_ready` is incomplete. The trajectory does not include `layout_ready` in `starting_stock` or installed steps, but the tool’s `produces` field does not explicitly state dependencies. This leaves ambiguity about whether `layout_ready` is a hidden prerequisite.  

**Next Step:**  
Install `layout_ready` before attempting `install_export` to resolve the prerequisite issue.
</trajectory_skill>

<trajectory_skill id="CU01-R11">


**Provisional Skill:**  
The observations establish that installing the `install_preview` tool is sufficient to achieve the required output `preview_ready`, as confirmed by the successful submission of the work order after this step. The trajectory shows that other components (e.g., `install_runtime`, `install_font`, etc.) were installed, but these are not required for the target output.  

**Tested vs. Untested Possibilities:**  
- **Ruled out:** Installing non-`preview_ready` components (e.g., `install_runtime`, `install_font`) is unnecessary for the required output, as the work order successfully completes after installing only `install_preview`.  
- **Untested:** The possibility that other components might be prerequisites for `preview_ready` remains unverified. The trajectory includes installations of unrelated components, which could be an alternative explanation for the success of the task (e.g., system dependencies not explicitly tied to the target output).  

**Alternative Explanations:**  
The success of the work order could be attributed to the system’s acceptance of `preview_ready` even if other components were installed, or to the fact that the required output was met independently of those installations. The trajectory does not confirm or rule out dependencies between components beyond the explicit `install_preview` step.
</trajectory_skill>

<trajectory_skill id="CU01-R13">


**Provisional Skill:**  
To achieve `print_ready`, install the components in the sequence `install_runtime`, `install_glyph`, `install_raster`, and `install_print`, followed by `submit_installation`. This sequence ensures all required outputs are met with minimal calls, as confirmed by the trajectory.  

**Observations:**  
- The trajectory confirms that installing `runtime_ready`, `glyph_ready`, `raster_ready`, and `print_ready` in this order leads to the successful submission of the work order.  
- The `required_output` (`print_ready`) is explicitly achieved after installing `install_print`, with no irreversible failures.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** Installing `print_ready` before `runtime_ready` would void the image (as per installation rules), but the trajectory’s steps avoid this by installing `runtime_ready` first.  
- **Untested:** Alternative sequences (e.g., installing `glyph_ready` before `runtime_ready`) are not ruled out, but the trajectory’s path is validated as effective.  

**Alternative Explanations:**  
- The order of installation may depend on implicit dependencies not explicitly stated in the tools, but the trajectory’s success suggests this sequence is valid.  
- Other component orders might also work, but the trajectory’s steps are a confirmed, minimal-path solution.  

**Rules Preserved:**  
- Install only missing components (none were pre-ready).  
- Reuse supplied outputs (none were needed here).  
- Submit when all required outputs (`print_ready`) are ready.
</trajectory_skill>

<trajectory_skill id="CU01-R14">


**Provisional Skill:**  
The trajectory establishes that installing components unrelated to the required output (`print_ready`) can trigger failure if prerequisites are unmet. The evidence rules out the possibility that `export_ready` is a prerequisite for `print_ready`, as the installation of `export_ready` failed due to missing processing dependencies, not because of `print_ready`. The untested possibility is whether `print_ready` depends on `export_ready`, but the observed failure of `export_ready` (due to missing prerequisites) suggests that the required output (`print_ready`) was not installed, not that `export_ready` was a prerequisite.  

**Observations:**  
- `glyph_ready`, `raster_ready`, `font_ready`, and `text_ready` were successfully installed.  
- `export_ready` failed with `missing_processing_prerequisite`, voiding the candidate.  
- `print_ready` was never installed, and the required output was not achieved.  

**Alternative Explanations:**  
- The failure of `export_ready` may stem from a missing prerequisite unrelated to `print_ready`, not a dependency on it.  
- The user may have incorrectly prioritized installing `export_ready` over `print_ready`, which is the actual target.  

**Rules Preserved:**  
- Installation of a component already ready or with missing prerequisites voids the image.  
- Only missing components needed for `required_output` (`print_ready`) should be installed.  
- `submit_installation` is only valid when all requested outputs are ready.
</trajectory_skill>