<trajectory_skill id="CU02-R01">


**Provisional Skill: Export Installation Sequence**  
The trajectory establishes that the required output `export_ready` is achieved by installing components in a specific order: `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_pdf`, and finally `install_export`. Observations confirm that all these components are installed before `export_ready` is produced, with work units and calls decrementing accordingly.  

**Tested Rule:**  
The evidence rules out the possibility of installing `export_ready` without first installing the preceding components (e.g., `runtime`, `glyph`, etc.), as the trajectory explicitly installs them prior to `export`.  

**Untested Possibility:**  
The sequence of installing non-export components before `export_ready` may be a dependency chain not explicitly stated in the instructions, suggesting that `export_ready` requires those components for functionality. However, this is not confirmed by the rules, as the common instructions only mandate installing missing components for the required output, not a fixed order.  

**Alternative Explanation:**  
The trajectory could reflect a policy of installing all components systematically (e.g., for compatibility or workflow), not strictly dependent on `export_ready`. The success of the task does not definitively prove the dependency, leaving room for other interpretations.  

**Key Rule:**  
`submit_installation` is triggered only when all requested outputs (including `export_ready`) are ready, aligning with the terminal submission in the trajectory.
</trajectory_skill>

<trajectory_skill id="CU02-R02">


**Provisional Skill:**  
The installation of `export_ready` requires `layout_ready` to be installed first. Observations from the trajectory confirm that attempting to install `export_ready` without `layout_ready` results in a `missing_processing_prerequisite` error, voiding the work order.  

**Observed Conditions:**  
- `glyph_ready` and `raster_ready` were installed successfully.  
- `runtime_ready` was pre-existing in the starting stock.  
- `export_ready` failed with a prerequisite error, indicating `layout_ready` was uninstalled or uninstalled.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Could `export_ready` be installed independently of `layout_ready`?  
- **Evidence Rules Out:** The failure to install `export_ready` in the trajectory confirms that `layout_ready` is a prerequisite, as the system voids the image upon missing dependencies.  

**Alternative Explanations:**  
- The error might stem from a misconfiguration in the toolchain, but the trajectory’s consistent outcome (prerequisite failure) supports the dependency rule.  
- `layout_ready` may not have been installed in the trajectory due to a missed step, not an inherent impossibility.  

**Applicability:**  
Install `layout_ready` before `export_ready` to avoid prerequisite errors. This rule applies to all instances where `export_ready` is required and `layout_ready` is not already present.
</trajectory_skill>

<trajectory_skill id="CU02-R13">


**Provisional Skill:**  
To achieve `print_ready`, install the `runtime`, `glyph`, `raster`, and `print` components in sequence. The observed trajectory confirms that installing these components in this order (with `runtime` first, then `glyph`, `raster`, and finally `print`) results in the successful submission of the work order.  

**Observations:**  
- The `print_ready` output is only achieved after installing the `print` component, which is confirmed in the final step of the trajectory.  
- The `runtime`, `glyph`, and `raster` components are installed prior to `print`, suggesting they may act as prerequisites or dependencies for the `print` component.  
- The system successfully submitted the work order after all required outputs (`print_ready`) were achieved, with no irreversible failures reported.  

**Tested Possibility:**  
The sequence `install_runtime → install_glyph → install_raster → install_print` is validated by the trajectory as a valid path to `print_ready`.  

**Untested Possibility:**  
It is not confirmed whether `print_ready` could be achieved without installing `runtime`, `glyph`, or `raster` (e.g., if `print` is independent of these components). The trajectory does not rule this out, as a single example cannot establish a universal rule.  

**Alternative Explanations:**  
- The `runtime`, `glyph`, and `raster` components may be part of a broader dependency chain for `print`, but their inclusion in this trajectory does not preclude other valid sequences.  
- The order of installation may be influenced by resource constraints (e.g., work units) or tool-specific rules not explicitly stated in the context.  

**Rules Preserved:**  
- Install only the missing components needed for the required output (`print_ready`).  
- Reuse supplied and completed outputs.  
- Submit when all requested outputs are ready.
</trajectory_skill>

<trajectory_skill id="CU02-R16">


**Provisional Skill:**  
The required output `raster_ready` must be explicitly installed to satisfy the work order. Installing other components (e.g., `font_ready`, `text_ready`) does not fulfill the target output. The failure in the trajectory occurred because the `raster_ready` component was never installed, despite the presence of `runtime_ready` in the starting stock.  

**Observed Conditions:**  
- The work order required `raster_ready` but no steps included installing it.  
- The trajectory’s steps focused on installing non-target components (`glyph_ready`, `font_ready`, etc.), which are irrelevant to the required output.  
- The final failure was due to a missing prerequisite for `install_print`, not the absence of `raster_ready`.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Could the `raster_ready` component be derived from other installed components (e.g., `layout_ready` or `screen_ready`)?  
- **Evidence Rules Out:** The public instructions state that components are supplier-locked and must be explicitly installed. No dependency chain exists between non-target components and `raster_ready`.  

**Alternative Explanation:**  
The failure was a side effect of attempting to install `install_print` (which failed due to a missing prerequisite), not a direct failure of the work order. The work order’s goal (`raster_ready`) was not addressed, but the system’s error message misattributed the failure to `install_print`.  

**Applicability:**  
Install `raster_ready` directly when the required output is specified, regardless of other installed components. Avoid attempting to fulfill the work order through indirect or unrelated installations.
</trajectory_skill>

<trajectory_skill id="CU02-R19">


**Provisional Skill:**  
To achieve `text_ready`, install the components in the sequence: `install_runtime`, `install_glyph`, `install_font`, then `install_text`. This sequence ensures all prerequisites for `text_ready` are met, as observed in the trajectory.  

**Observed Conditions:**  
- The trajectory confirms that installing `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` in order leads to the successful submission of `text_ready`.  
- Each installation step was successful, with no irreversible failures, and the required output was achieved after the final `install_text` action.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `text_ready` be achieved without installing `runtime_ready` (e.g., if `runtime` is not a prerequisite)? The trajectory does not exclude this possibility, as the success of the order relies on the observed sequence, not explicit dependency rules.  
- **Ruled-Out:** Installing `text_ready` before `font_ready` or `glyph_ready` would fail, as the trajectory shows that `text_ready` was only achieved after all prior components were installed.  

**Alternative Explanations:**  
- The order of installation may be dictated by the system’s internal dependencies, not explicitly stated in the instructions.  
- The `runtime` component might be a hidden prerequisite for `text_ready`, though this is not clarified in the task context.  

**Supported Rules:**  
1. Install components in the order required to satisfy the `required_output` (here, `text_ready`).  
2. Submit the work order only when all requested outputs are ready.  
3. Installation of a component that is already ready or with missing prerequisites voids the image.  

**Unresolved Cases:**  
- Whether `runtime` is a mandatory dependency for `text_ready` remains unverified.  
- Alternative sequences (e.g., installing `font_ready` before `glyph_ready`) could theoretically work but were not tested in this trajectory.
</trajectory_skill>