<trajectory_skill id="CU10-R01">


**Provisional Skill:**  
The required output `export_ready` is achieved by installing the `export` component **after** all other components are installed, as demonstrated in the trajectory. The observations confirm that each installation step is successful, and the final step (`install_export`) directly produces the required output, leading to submission.  

**Observed Conditions:**  
- All components (`runtime`, `glyph`, `font`, `text`, `raster`, `pdf`, `export`) are installed sequentially, with `export` installed last.  
- The `submit_installation` tool is used only after `export_ready` is confirmed in `available_outputs`.  
- Work units and calls decrease predictably with each installation, aligning with the rule that installation is single-use and consumes resources.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** Installing `export` before other components (e.g., `install_export` before `install_runtime`) would violate the trajectory’s observed order, as the required output is only accepted after `export_ready` is explicitly present.  
- **Untested:** Alternative orders (e.g., installing `install_pdf` before `install_raster`) could theoretically work, as the rules allow independent installations to be reordered. The trajectory’s specific sequence is one valid path, but others are not ruled out.  

**Alternative Explanations:**  
- The required output `export_ready` may depend on prior components (e.g., `runtime`, `font`, `text`), but the trajectory does not explicitly define dependencies.  
- The submission step could theoretically occur earlier if `export_ready` were already present, but the trajectory installs all components first, suggesting a procedural requirement to install all before finalizing.
</trajectory_skill>

<trajectory_skill id="CU10-R02">


**Provisional Skill:**  
The installation of `export_ready` requires a prerequisite component not present in the current state. The observed failure of `install_export` (step 4) confirms that a missing prerequisite exists, though its identity is not explicitly stated in the tool definitions.  

**Observed Conditions:**  
- `glyph_ready` and `font_ready` are available after step 3.  
- `runtime_ready` is pre-installed.  
- `install_export` fails with `missing_processing_prerequisite`, indicating an unmet dependency.  

**Untested Possibility vs. Evidence:**  
- **Untested:** `export_ready` may depend on `layout_ready` or `pdf_ready`, which were not installed.  
- **Evidence Rules Out:** `export_ready` does not require `font_ready` or `glyph_ready` (both are present but not explicitly tied to `export`).  

**Alternative Explanations:**  
- The prerequisite could be a hidden dependency not listed in tool descriptions.  
- The failure might result from a system-level constraint (e.g., work units or call limits) rather than a component dependency.  

**Resolution:**  
Install missing prerequisites (e.g., `layout_ready`, `pdf_ready`) before attempting `install_export` to satisfy the `missing_processing_prerequisite` condition.
</trajectory_skill>

<trajectory_skill id="CU10-R09">


**Provisional Skill:**  
To achieve `pdf_ready`, install the components in the sequence: `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_raster`, and finally `install_pdf`. This sequence ensures all prerequisites for `pdf_ready` are met, as observed in the trajectory.  

**Observations:**  
- The trajectory shows that installing `pdf` only succeeds after installing `runtime`, `glyph`, `font`, `text`, and `raster`, which are explicitly listed in the `available_outputs` post each step.  
- The `required_output` (`pdf_ready`) is achieved via `install_pdf`, which is the final action before submission.  
- The `starting_stock` confirms no pre-installed components, requiring all installations to be performed.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The sequence of installations (runtime → glyph → font → text → raster → pdf) is validated by the trajectory, as each step’s success depends on prior installations.  
- **Untested:** Alternative sequences (e.g., installing `install_layout` or `install_preview` before `pdf`) are not ruled out, but the trajectory does not include such steps.  

**Alternative Explanations:**  
- The observed order may reflect dependencies inferred from the tool’s `produces` attributes (e.g., `pdf_ready` requiring intermediate components like `raster_ready`).  
- The single successful trajectory does not confirm universal rules, as other paths (e.g., skipping `install_runtime`) would void the image per the instructions.  

**Rules Preserved:**  
- Install only missing components needed for `required_output` (`pdf_ready`).  
- Installation is single-use; missing prerequisites void the image.  
- Submission occurs only when all requested outputs are ready.
</trajectory_skill>

<trajectory_skill id="CU10-R11">


**Provisional Skill:**  
To achieve the required output `preview_ready`, install components in the sequence: `install_runtime`, `install_glyph`, `install_font`, `install_layout`, `install_screen`, and finally `install_preview`. Submit after the last installation. This sequence ensures all prerequisites are met, as each subsequent component is installed only after its dependencies (observed in the trajectory).  

**Observed Conditions:**  
- The trajectory confirms that installing `preview_ready` is possible only after installing `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, and `screen_ready`.  
- The `submit_installation` step succeeds when all required outputs are ready, validating that the final installation of `preview_ready` meets the target.  

**Un-tested Possibility:**  
Installing `preview_ready` before `screen_ready` or other components might fail due to missing prerequisites, but this scenario is not tested in the provided evidence.  

**Ruled Out by Evidence:**  
Installing a component (e.g., `preview_ready`) without prior installations of `runtime_ready`, `glyph_ready`, etc., would void the image, as per the rules. The trajectory shows that the agent avoided this by installing components in the correct order.  

**Alternative Explanations Preserved:**  
Other sequences (e.g., installing `install_pdf` or `install_export` first) are not required for `preview_ready`, but the trajectory does not test them. The skill is based on the observed success of the specific sequence.
</trajectory_skill>

<trajectory_skill id="CU10-R13">


**Provisional Skill:**  
To achieve `print_ready`, install the components in the sequence: `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_raster`, then `install_print`. This sequence ensures all prerequisites are met, allowing `print_ready` to be finalized and submitted successfully.  

**Observations Established:**  
- Installing components in the specified order (runtime → glyph → font → text → raster → print) leads to `print_ready` being available.  
- Each installation step is valid and does not void the image, as no component is reinstalled or installed with missing prerequisites.  
- The final `submit_installation` action is accepted, confirming all required outputs are met.  

**Untested Possibility:**  
Alternative installation orders (e.g., skipping `install_raster` or rearranging earlier components) might also achieve `print_ready`, though the trajectory does not test this.  

**Ruled Out:**  
- Installing `print_ready` without prior components (e.g., skipping `install_runtime` or `install_glyph`) would void the image, as the trajectory shows no such attempt.  
- Reusing already installed components (e.g., reinstalling `runtime_ready`) is invalid and would end the order, which is not observed here.  

**Alternative Explanations:**  
- The required output `print_ready` may depend on a hidden dependency chain (e.g., `install_raster` is a prerequisite for `print_ready` not explicitly stated in the rules).  
- The sequence of installations could be a heuristic for maximizing compatibility, but no formal dependency rules are enforced in the trajectory.  

**Note:** This skill is based on the observed trajectory and does not generalize to all possible scenarios.
</trajectory_skill>