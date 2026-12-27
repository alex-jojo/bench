<trajectory_skill id="CU04-R06">


**Provisional Skill:**  
The trajectory establishes that installing the `print` component in step 5 caused the work order to end with a `missing_processing_prerequisite` error, despite `glyph_ready` being achieved in step 4. This indicates that the `print` installation was invalid due to unmet dependencies, which is an **untested possibility** (installing `print` without prerequisites risks voiding the image).  

**Observed Conditions:**  
- `glyph_ready` was successfully installed (step 4).  
- `print` installation failed in step 5, ending the work order.  
- `runtime_ready` and other components (`screen_ready`, `font_ready`, `text_ready`) were installed but not required for the target output.  

**Distinguished Possibilities:**  
- **Rules out:** The failure was not due to missing `glyph_ready` (it was already present).  
- **Untested:** Installing `print` without prerequisites (e.g., missing dependencies) is invalid and voids the image, a scenario not confirmed in prior trajectories.  

**Alternative Explanations:**  
The `print` failure could stem from a specific prerequisite (e.g., `layout_ready` or `pdf_ready`) not being installed, but this is not explicitly observed. The skill avoids concluding a universal rule, as a single failure does not confirm a general dependency.  

**Supported Rule:**  
Install only components required for the `required_output` (`glyph_ready` in this case), and avoid unnecessary installations that may trigger prerequisites checks.
</trajectory_skill>

<trajectory_skill id="CU04-R09">


**Provisional Skill:**  
The trajectory demonstrates that installing components in the order `runtime`, `glyph`, `font`, `text`, `layout`, and finally `pdf` ensures the `pdf_ready` output is achieved. This sequence aligns with the rule that each installation must follow dependencies (e.g., `runtime` is a prerequisite for `glyph`, and `layout` is required for `pdf`).  

**Observations:**  
- The `pdf_ready` output is successfully achieved after installing all preceding components.  
- Each installation step consumes one work unit and reduces remaining calls, confirming the single-use constraint.  
- The `submit_installation` tool is used only after all required outputs are ready, adhering to the "submit when every requested output is ready" rule.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The sequence of installations (runtime → glyph → font → text → layout → pdf) is validated as effective for achieving `pdf_ready`.  
- **Untested:** Alternative installation orders (e.g., installing `layout` before `text` or `pdf` without `layout`) are not explored. The evidence does not rule out other valid sequences, as the problem states a single example cannot establish an "always/never" rule.  

**Alternative Explanations:**  
- The `pdf_ready` output might depend on `layout_ready` and `text_ready`, but the trajectory confirms these are installed before `pdf`.  
- The `runtime` component could be a foundational prerequisite, but its necessity is not explicitly stated in the rules, leaving room for alternative interpretations.  

**Rules Preserved:**  
- Installation is single-use and irreversible if prerequisites are missing.  
- Components are installed in an order that satisfies dependencies (e.g., `layout` precedes `pdf`).  
- Submissions are only allowed when all required outputs are ready.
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

<trajectory_skill id="CU04-R14">


**Skill Output:**

The trajectory demonstrates that the installation of `print_ready` failed due to a missing prerequisite, despite all necessary components (font_ready, glyph_ready, runtime_ready, screen_ready, text_ready, layout_ready, preview_ready) being installed. The error ("missing_processing_prerequisite") indicates an untested possibility: **the Print component may depend on an unlisted prerequisite** (e.g., a specific layout configuration or runtime parameter not explicitly mentioned in the tool descriptions). 

**Observed Rules:**  
- Installation of `print_ready` requires all listed components to be present.  
- The system enforces single-use installation, voiding the image if a prerequisite is missing.  

**Unresolved Cases:**  
- The failure suggests a dependency on an unlisted component (e.g., a hidden prerequisite like `layout_config_ready` or `preview_settings_ready`).  
- The error could also stem from a misordered installation (e.g., `print_ready` requiring `layout_ready` to be installed *after* `preview_ready`, which was not enforced).  

**Alternative Explanations:**  
- The error may be a system-level failure unrelated to component availability (e.g., work unit exhaustion, though work units were sufficient in this case).  
- The `print_ready` tool may have internal dependencies not aligned with the visible outputs.  

**Conclusion:**  
The installation of `print_ready` failed due to an untested prerequisite, but the available outputs confirm all visible components were installed. This highlights a gap in the dependency model, requiring further investigation into hidden or unlisted requirements.
</trajectory_skill>