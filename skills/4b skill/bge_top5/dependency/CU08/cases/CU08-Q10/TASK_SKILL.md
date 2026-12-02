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

<trajectory_skill id="CU08-R12">


**Skill Output**  
The trajectory demonstrates that installing `preview_ready` failed due to a missing prerequisite, specifically `layout_ready`. Observations confirm that `layout_ready` was not present in the available outputs when `install_preview` was attempted. This rules out the possibility of installing `preview_ready` independently of `layout_ready`.  

**Supported Rule**:  
- `install_preview` requires `layout_ready` to be installed prior to execution.  

**Unresolved Case**:  
- The trajectory does not confirm whether `layout_ready` is the sole prerequisite for `preview_ready` or if other components (e.g., `glyph_ready`, `font_ready`) are implicitly required.  

**Alternative Explanation**:  
- The failure could also result from a tool-specific constraint not explicitly stated in the rules, such as a dependency chain beyond the listed outputs. However, the evidence directly ties the failure to the absence of `layout_ready`.  

**Provisional Skill**:  
Install `layout_ready` before `preview_ready` to avoid prerequisite failures.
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

<trajectory_skill id="CU08-R20">


**Provisional Skill:**  
Install only the components directly required for the `required_output` (e.g., `text_ready`) and avoid unnecessary installations. The trajectory demonstrates that installing `glyph`, `font`, and `text` suffices for `text_ready`, but attempting to install `raster` (an unrelated component) triggers a failure due to a missing prerequisite, as the work order ended when `raster` was installed.  

**Observed Conditions:**  
- `runtime_ready` was pre-installed.  
- `glyph_ready`, `font_ready`, and `text_ready` were achieved via sequential installations.  
- Installing `raster` caused the work order to end with a `missing_processing_prerequisite` error, indicating that `raster` is not required for the target output.  

**Un-tested Possibility:**  
Could `raster` be part of an alternative pathway for `text_ready`? The evidence does not confirm this, as the required output was already fulfilled by `text_ready` without `raster`.  

**Evidence-Ruled-Out Possibility:**  
`raster` was not needed for the target output, so its installation was invalid and caused the failure. The trajectory confirms that `text_ready` is achievable independently of `raster`.  

**Alternative Explanations:**  
- The `missing_processing_prerequisite` could relate to `raster`’s own dependencies, not the target output.  
- The work order ended prematurely due to the invalid installation, not the target output’s status.  

**Rule Preservation:**  
- Install only components required for the `required_output`.  
- Avoid installing unrelated components that could invalidate the work order.  
- Submit when all requested outputs are ready, not when additional installations are attempted.
</trajectory_skill>