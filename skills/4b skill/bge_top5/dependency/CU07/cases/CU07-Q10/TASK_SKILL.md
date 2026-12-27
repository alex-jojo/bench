<trajectory_skill id="CU07-R01">


**Provisional Skill:**  
Install components in sequence: `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_raster`, `install_pdf`, and finally `install_export`, followed by `submit_installation`. This sequence ensures all prerequisites for `export_ready` are met, as observed in the trajectory.  

**Observations Establish:**  
- The required output `export_ready` is achieved only after installing all preceding components (glyph, font, text, layout, raster, pdf).  
- Each installation step is confirmed successful, with no irreversible failures, and the available_outputs list includes the newly installed component.  
- The submission is valid when all requested outputs (including `export_ready`) are present.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `export_ready` be achieved without installing all intermediate components (e.g., skipping `install_layout`)? The trajectory does not test this, so it remains unverified.  
- **Ruled-Out:** Installing `install_export` before other components (e.g., `install_font`) would fail, as the trajectory shows the export is installed last, and the submission succeeds only when all components are ready.  

**Alternative Explanations:**  
- The order of installations may not be strictly required, but the trajectory’s success suggests this sequence is a valid path.  
- The presence of `runtime_ready` in starting_stock may or may not be a prerequisite, but the trajectory does not link it to `export_ready`.  

**Rules Applicable:**  
- Install only missing components needed for `required_output` (`export_ready`).  
- Submit when all requested outputs are ready.  
- Installation is single-use; reinstalling a component voids the image.
</trajectory_skill>

<trajectory_skill id="CU07-R11">


**Provisional Skill:**  
To achieve `preview_ready`, the sequence of installing `runtime`, `glyph`, `font`, `text`, `layout`, and `screen` components is necessary, even though the required output is only `preview_ready`.  

**Observations Establish:**  
- The trajectory installs `runtime`, `glyph`, `font`, `text`, `layout`, and `screen` before `preview`, indicating dependencies or prerequisites for `preview_ready`.  
- Each installation step confirms the availability of the newly installed component (`runtime_ready`, `glyph_ready`, etc.) in the `available_outputs` list.  
- The final `submit_installation` confirms `preview_ready` is achieved after all prior installations.  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Could `preview_ready` be achieved without installing `runtime`, `glyph`, `font`, `text`, `layout`, or `screen`?  
- **Ruled Out:** The trajectory explicitly installs these components before `preview`, and the `available_outputs` list confirms their readiness, suggesting they are prerequisites for `preview_ready`.  

**Alternative Explanations:**  
- The required output might implicitly depend on these components (e.g., `preview_ready` requires a fully functional system with `runtime`, `font`, etc.).  
- The common instructions ("install only missing components for required_output") may not account for implicit dependencies, but the trajectory enforces a sequence regardless.  

**Applicability:**  
This skill applies when `preview_ready` is the target, and the system requires prior installations of other components to fulfill its requirements.
</trajectory_skill>

<trajectory_skill id="CU07-R12">


**Provisional Skill:**  
The installation of `preview_ready` requires prerequisite components to be installed first, as evidenced by the failure in the trajectory when `install_preview` was attempted without fulfilling its dependencies.  

**Observed Conditions:**  
- The `preview_ready` component could not be installed in the trajectory because its prerequisite (e.g., `layout_ready` or another unspecified component) was missing.  
- The available outputs after step 3 included `font_ready`, `glyph_ready`, `text_ready`, and `runtime_ready`, but `preview_ready` was not among them.  
- The failure was marked as `candidate_void` with `irreversible_failure: true`, indicating the installation attempt was invalid due to missing prerequisites.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Whether `preview_ready` depends on a specific component (e.g., `layout_ready`) not explicitly mentioned in the tools or instructions.  
- **Evidence Rules Out:** The user did not install `layout_ready` or other required components before attempting `install_preview`, leading to the failure.  

**Alternative Explanations:**  
- The failure might result from a system-level constraint (e.g., insufficient work units) rather than a missing prerequisite, though the trajectory shows work units decreased but not to zero.  
- The prerequisite could be a non-component dependency (e.g., a configuration step) not modeled in the tools.  

**Resolution Note:**  
Install all required prerequisites (e.g., `layout_ready`) before attempting `install_preview` to avoid invalidation.
</trajectory_skill>

<trajectory_skill id="CU07-R13">


**Provisional Skill:**  
Installing the `install_print` tool produces `print_ready`, which is the required output for this work order. The trajectory confirms that installing `print` after other components (e.g., `runtime`, `glyph`, `font`, etc.) leads to `print_ready` being available, satisfying the task goal.  

**Observed Conditions:**  
- The `install_print` action directly generates `print_ready` (as per its `produces` field).  
- The sequence of installations (e.g., `runtime`, `glyph`, `font`, `text`, `layout`, `raster`, then `print`) ensures all prerequisites for `print_ready` are met, though no explicit dependencies are defined in the rules.  
- The final `submit_installation` action is valid because `print_ready` is achieved, aligning with the `required_output` of the work order.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could alternative components (e.g., `install_export` or `install_pdf`) indirectly enable `print_ready` via unspecified dependencies?  
- **Ruled-Out:** The trajectory explicitly installs `print` to produce `print_ready`, and the rules state that only the missing components needed for `required_output` should be installed. Since `print_ready` is the target, no other component is required.  

**Alternative Explanations:**  
- The success of the task relies on the correct order of installations, but no rules explicitly enforce this sequence.  
- The `submit_installation` step is valid only when all requested outputs (here, `print_ready`) are ready, which is confirmed by the trajectory.  

**Supported Rules:**  
1. `install_print` → `print_ready` (direct production).  
2. Submit only when all required outputs are ready.  
3. Install only missing components (no redundant installations).  

**Unresolved Case:**  
Whether `print_ready` depends on other components (e.g., `runtime` or `layout`) is not explicitly addressed in the rules, but the trajectory assumes their installation as part of the process.
</trajectory_skill>

<trajectory_skill id="CU07-R20">


**Provisional Skill:**  
The observations establish that installing the `text_ready` component is sufficient to fulfill the required output, as confirmed by the successful installation in step 3. The attempt to install `print_ready` in step 4 failed due to a missing prerequisite, which is not required for the target output (`text_ready`). This rules out the necessity of `print_ready` for the task.  

**Un tested possibility:**  
The evidence does not confirm whether `print_ready` depends on `text_ready` (e.g., a dependency chain). The failure could stem from an untested prerequisite (e.g., `layout_ready` or `pdf_ready`) for `print_ready`, which is not required for the target output.  

**Alternative explanation:**  
The failure in step 4 may result from an invalid installation attempt (e.g., `print_ready` is not part of the required output chain) rather than a direct conflict with `text_ready`. The trajectory’s failure does not definitively prove `print_ready` is irrelevant, but the required output is achieved without it.  

**Rules supported:**  
- Installing `text_ready` alone satisfies the required output.  
- Attempting to install non-required components (e.g., `print_ready`) without prerequisites voids the image.  
- Single-use installations cannot be reused or reordered if they fail.  

**Unresolved case:**  
Whether `print_ready` is dependent on `text_ready` (e.g., a hidden prerequisite) remains untested.
</trajectory_skill>