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

<trajectory_skill id="CU02-R08">


**Provisional Skill:**  
The trajectory establishes that installing the `preview_ready` component failed due to a missing prerequisite, terminating the work order. This confirms that **preview_ready cannot be installed without its required dependencies**, as evidenced by the `missing_processing_prerequisite` failure.  

**Observed Conditions:**  
- `layout_ready` was successfully installed and available in the final state.  
- `preview_ready` installation failed, with no further actions allowed.  
- The required output (`layout_ready`) was achieved, but the failure to install `preview_ready` highlights a dependency issue.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Ruled-Out:** `preview_ready` can be installed independently of other components (e.g., without requiring `layout_ready` or `text_ready`). The failure indicates a prerequisite not met, not an invalid tool use.  
- **Untested:** The missing prerequisite for `preview_ready` could be a component not explicitly mentioned (e.g., `print_ready` or `pdf_ready`), as the trajectory does not specify which component was missing.  

**Alternative Explanations:**  
- The failure might stem from a system-level constraint (e.g., work units exhausted) rather than a missing component, though the observation explicitly states `missing_processing_prerequisite`.  
- The `preview_ready` installation could have been invalid due to an unlisted dependency, but this remains unverified.  

**Supported Rule:**  
Installation of a component voids the image if its prerequisite is missing, as the `preview_ready` attempt ended the order.  
**Unresolved Case:** The exact missing prerequisite for `preview_ready` is not identified in this trajectory.
</trajectory_skill>

<trajectory_skill id="CU02-R11">


**Provisional Skill:**  
The trajectory establishes that installing components in the sequence `runtime`, `glyph`, `font`, `text`, `layout`, `screen`, and finally `preview` ensures `preview_ready` is achieved, as each installation step succeeds and the final submission is accepted. This sequence is necessary to meet the `required_output` of `preview_ready`, as the system does not allow installing `preview` without prior components (e.g., `runtime`, `font`, etc.), which are required for the installation to succeed.  

**Observed Conditions:**  
- Each installation step (e.g., `install_runtime`, `install_glyph`, etc.) is successful, with no irreversible failures.  
- The `preview_ready` output is added to `available_outputs` after installing `preview`.  
- The final `submit_installation` action is executed successfully, confirming all required outputs are ready.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** Installing `preview` without prior components (e.g., `runtime`, `font`, etc.) would void the image, as per the rule that missing prerequisites invalidate the installation. The trajectory confirms this by requiring all components to be installed sequentially.  
- **Untested:** Whether alternative sequences (e.g., skipping `runtime` or `font`) could still result in `preview_ready` without voiding the image. The evidence does not address this, as the trajectory only tests the specific sequence provided.  

**Alternative Explanations:**  
- The success of the sequence might depend on the order of installation, but no explicit dependencies are defined in the rules.  
- The `preview_ready` output could theoretically be achieved through other means (e.g., reordering components), but the trajectory does not test this.  

**Key Rule:**  
The system enforces that `preview_ready` requires prior installation of `runtime`, `font`, `text`, `layout`, and `screen`, as these are the components installed before `preview` in the trajectory. This sequence is inferred from the successful execution of the steps.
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