<trajectory_skill id="CU08-R01">


**Provisional Skill:**  
The trajectory establishes that installing components in the order of `glyph`, `font`, `text`, `layout`, `raster`, `pdf`, and finally `export` reliably achieves the required output `export_ready`, given the starting stock includes `runtime_ready`. This sequence ensures all prerequisite components are installed before `export`, avoiding irreversible failures.  

**Observations:**  
- Each installation step is successful, with no irreversible failures.  
- After installing `export`, `export_ready` is added to `available_outputs`, satisfying the required output.  
- The final `submit_installation` is accepted, confirming the task is complete.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could a different sequence (e.g., installing `export` earlier or omitting some components) still achieve `export_ready`? The trajectory does not test this, as the required output depends on the full chain of installations.  
- **Ruled-Out:** Installing `export` without prior components (e.g., `glyph` or `font`) would void the image, as the trajectory shows each step is necessary for success.  

**Alternative Explanations:**  
- The success of the trajectory may rely on the specific order of installations, not just the presence of all components.  
- The starting stock’s `runtime_ready` might be a red herring, as the required output depends on the full chain of installations, not just runtime.  

**Rules Applied:**  
- Install only missing components needed for `required_output` (export).  
- Reuse supplied outputs (e.g., `runtime_ready`).  
- Submit when all requested outputs are ready.
</trajectory_skill>

<trajectory_skill id="CU08-R06">


**Provisional Skill:**  
The trajectory confirms that installing the `install_glyph` component directly achieves the required output `glyph_ready`, which satisfies the work order's goal. The failure in step 5 (`install_print`) was caused by a missing prerequisite, not due to the required output being unmet. The evidence rules out the necessity of installing additional components (e.g., `install_print`) beyond the required output.  

**Observed Conditions:**  
- `glyph_ready` is produced by `install_glyph` and becomes available after the first step.  
- Installing non-required components (e.g., `install_font`, `install_text`, `install_screen`) does not affect the required output but consumes work units and calls.  
- The failure in step 5 (`install_print`) is due to an unmet prerequisite, not because `glyph_ready` was missing.  

**Untested Possibility:**  
Could `install_print` be a prerequisite for `glyph_ready`? The evidence does not support this, as `glyph_ready` is achieved independently.  

**Resolved Case:**  
The required output `glyph_ready` is confirmed to be achievable via `install_glyph` alone. Further installations beyond the required output are unnecessary and may introduce errors if prerequisites are unmet.
</trajectory_skill>

<trajectory_skill id="CU08-R11">


**Provisional Skill:**  
The required output `preview_ready` is achieved by installing a sequence of components (runtime, glyph, font, text, screen) prior to `preview_ready`, as each installation step confirms the availability of newly added outputs. The trajectory demonstrates that installing these components in order ensures the final submission of `preview_ready` without voiding the image.  

**Observations Establish:**  
- **Dependencies:** The `preview_ready` output is only available after installing `runtime`, `glyph`, `font`, `text`, and `screen` components, as these are the only outputs present in the final available_outputs list before submission.  
- **Single-Use Rule:** Installing a component that is already ready (e.g., `runtime_ready` in step 1) does not void the image, but the trajectory avoids such cases by installing components sequentially.  
- **Reordering Validity:** The trajectory installs components in a specific order, but the common instructions permit independent installations to be reordered, suggesting flexibility in installation sequences.  

**Untested Possibility vs. Ruled Out:**  
- **Ruled Out:** Installing `preview_ready` without prior installations of `runtime`, `glyph`, `font`, `text`, or `screen` would void the image (per the "missing prerequisite" rule), as the trajectory confirms these components are required.  
- **Untested:** Whether `preview_ready` can be achieved by installing fewer components (e.g., skipping `runtime` or `screen`) is unverified. The trajectory assumes all components are necessary, but this remains an open case.  

**Alternative Explanations:**  
- The sequence of installations may be a result of the tool's default behavior rather than a strict dependency rule.  
- The `preview_ready` output might depend on implicit system requirements (e.g., `runtime` for core functionality), but this is not explicitly stated in the rules.  

**Key Rule:**  
Install components in any order as long as they are installed before the required output, but the trajectory’s success confirms that the required output depends on a specific set of prior installations.
</trajectory_skill>

<trajectory_skill id="CU08-R13">


**Provisional Skill:**  
To achieve `print_ready`, install components in the sequence: `runtime`, `glyph`, `font`, `text`, `layout`, `raster`, then `print`. This sequence ensures all prerequisites for `print_ready` are met, as confirmed by the trajectory.  

**Observations Establish:**  
- Installing components in this order leads to `print_ready` (step 7).  
- Each installation step reduces `work_units` and increases `available_outputs` as expected.  
- The final `submit_installation` confirms `print_ready` is achieved (step 8).  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Installing components in a different order (e.g., skipping `raster` or reordering `layout`/`text`) might still achieve `print_ready`, though the trajectory does not confirm this.  
- **Ruled Out:** Installing a component already ready (e.g., `runtime` before step 1) would void the image, but the trajectory shows all components are installed once.  

**Alternative Explanations:**  
- The required `print_ready` may depend on multiple components, but the trajectory confirms all dependencies are met via the sequence.  
- The single example does not prove this sequence is the only valid path, but it is a valid method given the constraints.
</trajectory_skill>

<trajectory_skill id="CU08-R14">


**Provisional Skill:**  
The installation of `print_ready` fails when its prerequisite components (e.g., `layout_ready`) are not installed, even if other components (e.g., `screen_ready`, `text_ready`) are present. The evidence rules out the possibility that `print_ready` can be achieved without `layout_ready`, as the trajectory’s attempt to install `print` resulted in a "missing_processing_prerequisite" error.  

**Observed Conditions:**  
- Starting stock includes `runtime_ready`.  
- `install_print` was attempted after `install_screen`, `install_text`, `install_font`, and `install_glyph`, but failed due to a missing prerequisite.  
- Available outputs at failure: `font_ready`, `glyph_ready`, `runtime_ready`, `screen_ready`, `text_ready` (no `layout_ready`).  

**Un-tested Possibility vs. Ruled-Out Case:**  
- **Ruled-Out:** `print_ready` can be installed without `layout_ready` (the missing prerequisite).  
- **Un-tested:** Whether `print_ready` depends on a different uninstalled component (e.g., `preview_ready` or `raster_ready`) not explicitly linked in the trajectory.  

**Alternative Explanation:**  
The failure could stem from a dependency chain not fully explored in the trajectory, such as `print_ready` requiring both `layout_ready` and `screen_ready`, or a system-level constraint not captured by the tools’ descriptions. The evidence does not confirm or deny this.
</trajectory_skill>