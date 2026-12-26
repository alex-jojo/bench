<trajectory_skill id="CU10-R04">


**Provisional Skill:**  
Install only the components explicitly required for the target output (`font_ready`) and submit immediately upon completion. Avoid installing unrelated components unless they are prerequisites for the target.  

**Observed Conditions:**  
- The required output (`font_ready`) was successfully achieved in step 2.  
- The task failed in step 4 due to an invalid installation of `install_pdf`, which was not a prerequisite for `font_ready`.  
- The system enforces that installing a component with missing prerequisites voids the image and ends the order.  

**Tested vs. Untested Possibilities:**  
- **Ruled out:** Installing `pdf` was unnecessary and violated the rule to install only missing components for the target output.  
- **Untested:** Whether installing non-target components (e.g., `text`) could be justified as prerequisites for `font_ready` (e.g., if `text` were a dependency). The evidence does not confirm or deny this, as the task was already completed when `font_ready` was achieved.  

**Alternative Explanations:**  
- The failure in step 4 may have been a system error unrelated to the target output, but the trajectory attributes it to a missing prerequisite.  
- The agent’s decision to install `text` and `pdf` after `font_ready` was completed contradicts the instruction to submit when all requested outputs are ready.  

**Supported Rules:**  
1. Submit the order immediately after all required outputs are ready.  
2. Installing a component with missing prerequisites voids the image and ends the order.  
3. Install only components necessary for the required output.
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

<trajectory_skill id="CU10-R14">


**Provisional Skill:**  
The trajectory demonstrates that installing `print_ready` failed due to a missing prerequisite, despite `text_ready`, `layout_ready`, `font_ready`, `glyph_ready`, and `runtime_ready` being available. The system rules out the necessity of these components for `print_ready`, but an untested possibility remains: `print_ready` may require an unlisted component (e.g., `preview_ready` or `raster_ready`) or a dependency not explicitly tied to the installed outputs.  

**Observations:**  
- `print_ready` installation failed with `missing_processing_prerequisite` after installing `text_ready`, `layout_ready`, and other components.  
- `runtime_ready` was already present in the starting stock.  
- All installed components (`glyph_ready`, `font_ready`, `layout_ready`, `text_ready`) are explicitly listed as available in the final state.  

**Unresolved Cases:**  
- The failure suggests a hidden dependency not captured in the available_outputs or required_output definitions.  
- The system may enforce a dependency chain (e.g., `print_ready` requires `text_ready` and `runtime_ready`, but `runtime_ready` was not properly validated).  

**Alternative Explanations:**  
- The error could result from a tool-specific constraint (e.g., `install_print` requires a specific order of installations not followed).  
- The `missing_processing_prerequisite` may refer to a non-output dependency (e.g., a configuration or environment state).  

**Rules Preserved:**  
- Installation of `print_ready` is single-use and voids the image if prerequisites are unmet.  
- Only components in `starting_stock` or explicitly installed are valid for `required_output`.
</trajectory_skill>