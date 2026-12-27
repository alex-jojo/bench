<trajectory_skill id="CU04-R01">


**Provisional Skill:**  
The required output `export_ready` is achieved by sequentially installing components in the order: `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_pdf`, and finally `install_export`. Each installation step is confirmed as successful, and the final `install_export` step produces the required output.  

**Observations Establish:**  
- All components (runtime, glyph, font, text, layout, pdf, export) are installed in the specified order, with each step confirmed as `processing_completed`.  
- `export_ready` is added to `available_outputs` after the final `install_export` step.  
- The required output is achieved only after all preceding components are installed, as no prior component is missing in the trajectory.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** `export_ready` cannot be achieved without installing all prior components (e.g., skipping `install_runtime` or `install_pdf`). The trajectory shows that installing `export` without these steps would violate the "single-use" rule, as the image would be voided.  
- **Untested:** Whether alternative installation orders (e.g., installing `install_pdf` before `install_layout`) could still yield `export_ready` without violating dependencies. The trajectory only demonstrates one valid sequence, leaving this possibility unverified.  

**Alternative Explanations:**  
- The order of installations may be dictated by dependencies not explicitly stated in the rules, but the trajectory confirms that the observed sequence is valid.  
- The `submit_installation` step is triggered only when all required outputs are ready, which aligns with the final step in the trajectory.
</trajectory_skill>

<trajectory_skill id="CU04-R07">


**Provisional Skill:**  
The trajectory establishes that installing the `install_layout` component after sequentially installing `install_runtime`, `install_glyph`, `install_font`, and `install_text` successfully achieves `layout_ready` and completes the work order.  

**Observations:**  
- Each installation step (e.g., `install_runtime`, `install_glyph`) produces its respective output (e.g., `runtime_ready`, `glyph_ready`) without voiding the image.  
- The final `submit_installation` action is accepted because all required outputs (`layout_ready`) are ready, confirming the workflow’s validity.  
- The sequence of installations (runtime → glyph → font → text → layout) is critical for achieving the required output, as earlier steps enable the final layout installation.  

**Untested Possibility:**  
Could installing `install_layout` before `install_text` or other dependencies still result in `layout_ready`? The evidence does not test this, as the trajectory assumes a specific order.  

**Ruled-Out Explanation:**  
Installing a component that is already ready (e.g., `layout_ready` before step 5) would void the image, but the trajectory confirms that `layout_ready` was not pre-existing.  

**Alternative Explanations:**  
- The success of `submit_installation` could depend on the exact order of installations, but the trajectory’s success does not confirm this as a universal rule.  
- The single-use constraint applies only if a component is installed when already ready, which was not the case here.
</trajectory_skill>

<trajectory_skill id="CU04-R11">


**Provisional Skill:**  
The trajectory demonstrates that installing the `install_preview` tool directly produces the required output `preview_ready`, even when other components (e.g., `install_runtime`, `install_glyph`, `install_screen`) are installed beforehand. The observations confirm that `preview_ready` is achieved through the installation of `install_preview`, and the system accepts the submission when `preview_ready` is present, regardless of other installed components.  

**Observed Conditions:**  
- Installing `install_preview` directly results in `preview_ready` being added to `available_outputs`.  
- The required output `preview_ready` is achieved without dependencies on other components, as the system accepts submission when `preview_ready` is present.  
- The trajectory includes unnecessary installations (e.g., `install_runtime`, `install_glyph`) but does not invalidate the required output.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Whether installing non-required components (e.g., `install_runtime`) could be a prerequisite for `preview_ready` in other scenarios.  
- **Evidence Rules Out:** The necessity of installing `install_runtime`, `install_glyph`, or `install_screen` for `preview_ready`, as the required output is achieved independently of these components.  

**Alternative Explanations:**  
- The order of installation (e.g., `install_runtime` before `install_preview`) may be a procedural artifact rather than a dependency.  
- The system allows submission when `preview_ready` is present, even if other components are installed, implying that the required output is the sole criterion for success.
</trajectory_skill>

<trajectory_skill id="CU04-R12">


**Provisional Skill:**  
The trajectory demonstrates that installing the `preview_ready` component failed due to a missing prerequisite, as the installation attempt resulted in a `candidate_void` with an irreversible failure. The observations confirm that the required output (`preview_ready`) was not achieved, and the failure is attributed to unmet dependencies.  

**Established Conditions:**  
- The `install_preview` tool was attempted but failed, voiding the candidate image.  
- The available outputs after step 3 include `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`, but `preview_ready` remains unachieved.  
- The failure is explicitly tied to a missing processing prerequisite, though the specific component or condition causing this is not identified in the trajectory.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The failure is confirmed to be due to a missing prerequisite, not an incorrect installation or duplicate installation.  
- **Untested:** The specific prerequisite (e.g., `layout_ready`, `pdf_ready`, or another component) that must be installed before `preview_ready` is not resolved in this trajectory. Alternative explanations include uninstalled dependencies or work-unit constraints, but these are not explicitly validated.  

**Preserved Alternatives:**  
- The prerequisite could be a component not listed in the available_outputs (e.g., `layout_ready` or `pdf_ready`).  
- The failure might also result from insufficient work units, though the trajectory shows work units decreased from 11 to 7, suggesting units were available.  
- The required_output (`preview_ready`) may depend on an untested sequence of installations not attempted in this case.  

**Rule Applicability:**  
- **Installation Prerequisites:** Installing a component with missing prerequisites voids the image (confirmed by the `candidate_void` outcome).  
- **Single-Use Installations:** Installing a component already ready or with missing prerequisites permanently voids the image (aligned with the failure).  
- **Goal Scope:** The required output (`preview_ready`) is not achieved, necessitating additional installations of unresolved dependencies.
</trajectory_skill>

<trajectory_skill id="CU04-R13">


**Provisional Skill:**  
The trajectory demonstrates that installing components in sequence (glyph, font, text, layout, pdf, raster, print) until the required output **print_ready** is achieved satisfies the work order. Each installation step is validated by the system, and the final submission confirms **print_ready** is ready.  

**Observations Establish:**  
- **Confirmed Rule:** Installing components in any order (as long as they are legally installed) is permitted, but the trajectory shows a linear sequence of installations.  
- **Required Output:** **print_ready** is achieved via the final install step, and the system accepts the submission when all requested outputs (including **print_ready**) are ready.  
- **Starting Stock:** **runtime_ready** is pre-installed, and no reinstallation is needed.  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Whether installing **print_ready** before other components (e.g., **glyph**, **font**) would still satisfy the work order. The trajectory does not test this scenario.  
- **Ruled Out:** Installing a component already ready (e.g., **runtime_ready**) or missing prerequisites (e.g., **font_ready** before **glyph_ready**) would void the image, but the trajectory avoids such errors.  

**Alternative Explanations:**  
- The sequence of installations may be a coincidence or follow a dependency chain not explicitly defined in the rules.  
- The system may accept **print_ready** independently of other components, though the trajectory assumes a dependency.  

**Supported Rules:**  
- Install only missing components needed for **required_output** (**print_ready**).  
- Submit when all requested outputs are ready.  
- Installation is single-use; voiding the image occurs only if a component is already ready or prerequisites are missing.
</trajectory_skill>