<trajectory_skill id="CU06-R01">


**Provisional Skill:**  
The trajectory establishes that the **Export component** (`export_ready`) must be installed **after** a sequence of prior installations (`runtime`, `glyph`, `font`, `text`, `layout`, `pdf`). This sequence is necessary for the Export component to be valid, even though the required output (`export_ready`) is explicitly stated. The skill highlights that **dependencies between components are implicitly enforced** through the order of installations, despite the common instruction to install only the missing components for the required output.  

**Observed Conditions:**  
- The Export component is installed **last** in the sequence, with all prior components (`runtime`, `glyph`, `font`, `text`, `layout`, `pdf`) already available.  
- The submission is successful (`publication_accepted`), confirming that `export_ready` is achieved.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could the Export component be installed **independently** (without prior installations)? The trajectory does not test this scenario.  
- **Ruled Out:** The Export component **cannot be installed without** the prior components, as the trajectory shows that all prior installations are required for the Export to be valid.  

**Alternative Explanations:**  
- The sequence of installations may be a result of **system constraints** (e.g., dependency chains not explicitly stated in the rules).  
- The order could be a **suboptimal path** (e.g., installing unnecessary components) but still valid due to the single-use installation rule.  

**Key Rule:**  
The trajectory confirms that **installation order matters** for component validity, even when the required output is explicitly stated. This overrides the instruction to install only the necessary components, implying hidden dependencies.
</trajectory_skill>

<trajectory_skill id="CU06-R02">


**Provisional Skill:**  
Installing the `export_ready` component requires a prerequisite that is not met in this trajectory, leading to a failed installation.  

**Observations Establish:**  
- The `install_export` action was attempted but failed with a `missing_processing_prerequisite` error.  
- After installing `glyph_ready` and `font_ready`, the available outputs include `glyph_ready`, `font_ready`, and `runtime_ready`, but `export_ready` remains uninstalled.  
- The system voided the candidate installation of `export_ready` due to a missing prerequisite, confirming that the installation cannot proceed without fulfilling additional conditions.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** The missing prerequisite could be a component (e.g., `layout_ready` or `pdf_ready`) not explicitly mentioned in the trajectory.  
- **Ruled-Out:** The failure is not due to an already installed component (e.g., `export_ready` was not present initially) but a missing dependency not identified in the observed steps.  

**Alternative Explanations:**  
- The prerequisite might be a hidden dependency not listed in the available outputs.  
- The failure could result from a system-level constraint (e.g., insufficient work units) rather than a missing component, though the trajectory shows work units were sufficient (11 initially, 8 remaining).  

**Applicability:**  
This rule applies to any `install_export` attempt where prerequisites are unmet, requiring further investigation into dependencies not explicitly tracked in the trajectory.
</trajectory_skill>

<trajectory_skill id="CU06-R03">


**Provisional Skill:**  
The trajectory confirms that installing the `Runtime`, `Glyph`, and `Font` components in sequence achieves the required output `font_ready`. Observations show that each installation step is valid, with no irreversible failures, and the final submission is accepted.  

**Established Conditions:**  
- **Font readiness** is achieved by installing `Font` after `Runtime` and `Glyph`, which are prerequisites (as their absence would void the image if installed after `Font`).  
- **Single-use installation** rules are respected: no component is reinstalled, and all steps are valid.  
- **Independent installations** can be reordered (as per rules), but the trajectory’s success depends on the specific sequence of `Runtime → Glyph → Font`.  

**Untested Possibility:**  
Could `Font` be installed independently of `Runtime` and `Glyph` (e.g., skipping them)? The evidence rules this out, as installing `Font` without its prerequisites would void the image (per the "missing prerequisite" rule).  

**Alternative Explanation:**  
The sequence `Runtime → Glyph → Font` may reflect implicit dependencies (e.g., `Runtime` enables system operations, `Glyph` provides visual elements, and `Font` is the final output). However, the rules allow reordering, so this sequence is not strictly required—only effective in this case.  

**Unresolved Case:**  
Whether other components (e.g., `Export`, `PDF`) are dependencies for `Font` is untested. The trajectory focuses on `Font`, but the system’s design may involve hidden interdependencies.
</trajectory_skill>

<trajectory_skill id="CU06-R04">


**Provisional Skill:**  
The trajectory confirms that installing `install_pdf` failed due to a missing prerequisite, despite `font_ready` being successfully achieved. The observed steps establish that `font_ready` is independently installable without relying on `pdf_ready` or other components like `text_ready` or `glyph_ready`. However, the failure to install `pdf` (due to an unlisted prerequisite) highlights an untested possibility: **whether `pdf_ready` requires a dependency not explicitly documented in the tool descriptions**.  

**Evidence rules out:**  
- `font_ready` is achievable independently (confirmed by step 2).  
- `pdf_ready` cannot be installed without a prerequisite (step 4 fails with `missing_processing_prerequisite`).  

**Unresolved case:**  
The failure to install `pdf` may stem from an undocumented dependency, but the task’s success (achieved `font_ready`) is not contingent on `pdf`. This leaves open the question of whether `pdf`’s installation requires a prerequisite not specified in the tool metadata.  

**Supported rules:**  
- Install only missing components needed for `required_output` (here, `font_ready`).  
- Installation of a component already ready or with missing prerequisites voids the image.  
- `submit_installation` is valid only when all requested outputs (e.g., `font_ready`) are ready.
</trajectory_skill>

<trajectory_skill id="CU06-R05">


**Provisional Skill:**  
Install the required component (`glyph_ready`) directly when it is not already ready, as demonstrated in the trajectory. The observation confirms that installing `glyph` achieves the target output without requiring prior installations of other components (e.g., `runtime`).  

**Observed Conditions:**  
- The initial state has no ready outputs.  
- Installing `runtime` first (though not required) is allowed but not necessary for achieving `glyph_ready`.  
- Installing `glyph` directly results in `glyph_ready` being available, satisfying the required output.  
- Submission succeeds when all requested outputs are ready, regardless of intermediate steps.  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Could installing `runtime` first be a prerequisite for `glyph`? The trajectory shows it is not required, but this remains unverified in other cases.  
- **Ruled Out:** Installing `glyph` while `runtime` is already ready (as in this case) does not void the image, confirming that components are independent.  

**Alternative Explanations:**  
- Other components (e.g., `runtime`) may be installed for unrelated purposes, but they are not prerequisites for `glyph`.  
- The order of installations (e.g., `runtime` before `glyph`) is permissible but not mandatory.  

**Supported Rules:**  
1. Install the required component (`glyph`) directly when it is not ready.  
2. Submission is valid when all requested outputs are ready, regardless of intermediate steps.  
3. Installing a component already ready or with missing prerequisites voids the image, but this did not occur here.
</trajectory_skill>

<trajectory_skill id="CU06-R06">


**Skill Output:**  
The trajectory establishes that installing the `glyph` component directly achieves the required output `glyph_ready`, as confirmed by its successful installation in step 1. The subsequent installations of `font`, `screen`, and `text` are unnecessary for the target output, though they do not violate rules (independent legal installations may be reordered).  

**Observed Rules:**  
- Installing `glyph` alone satisfies the required output `glyph_ready`.  
- The failure in step 5 (`install_print`) is attributed to a missing prerequisite, but this is unrelated to the target output. The evidence does not confirm whether the missing prerequisite pertains to `print` or another component.  

**Unresolved Cases:**  
- The failure during `install_print` (step 5) is untested: the trajectory does not specify what prerequisite was missing, nor does it clarify if this failure affects other components.  
- The installation of non-target components (`font`, `screen`, `text`) is allowed but not required, leaving open the possibility that they might be needed in other contexts.  

**Conclusion:**  
The skill confirms that `glyph_ready` is achieved by installing `glyph`, and other installations are optional. The `install_print` failure remains an unresolved exception requiring further investigation.
</trajectory_skill>

<trajectory_skill id="CU06-R07">


**Provisional Skill:**  
The trajectory confirms that installing components in the order of `install_runtime`, `install_glyph`, `install_font`, `install_text`, and finally `install_layout` ensures the `layout_ready` output is achieved. This sequence satisfies the required output by sequentially installing prerequisites (runtime, glyph, font, text) before layout, avoiding irreversible failures.  

**Observed Conditions:**  
- All installations in the trajectory were successful (`processing_completed` status).  
- `layout_ready` was achieved after installing four prerequisite components, aligning with the required output.  
- Work units and calls decreased predictably with each step, confirming no wasted actions.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** Installing `layout` before `runtime`, `glyph`, or `font` would violate the "prerequisite" rule, as the trajectory shows such an attempt would void the image.  
- **Untested:** Alternative orders (e.g., installing `install_text` before `install_font`) might still work if prerequisites are met, but the trajectory does not explore this.  

**Alternative Explanations:**  
- The success of the sequence could depend on the specific dependencies of `layout`, which are not fully specified in the rules.  
- The required output (`layout_ready`) might be achievable through other combinations of installations, but the trajectory only demonstrates one valid path.  

**Rules Preserved:**  
- Install only missing components needed for `required_output`.  
- Single-use installations; voiding the image if prerequisites are missing.  
- Reuse supplied outputs (e.g., `runtime_ready` was already available in the starting stock).
</trajectory_skill>

<trajectory_skill id="CU06-R08">


**Provisional Skill:**  
The trajectory demonstrates that installing the `preview_ready` component in step 6 failed due to a missing prerequisite, despite `layout_ready` being successfully installed earlier. This failure rules out the possibility of installing `preview_ready` without its dependencies being met. However, the evidence does not specify which prerequisite was missing, leaving open the untested possibility that `preview_ready` depends on an unstated component (e.g., `print_ready` or `raster_ready`).  

**Observed Conditions:**  
- `layout_ready` was successfully installed (step 4), satisfying the required output.  
- Installing `preview_ready` (step 6) triggered a `candidate_void` error, indicating a missing prerequisite.  
- Other components (`glyph_ready`, `font_ready`, `text_ready`, `raster_ready`) were installed without failure, but their relevance to the required output (`layout_ready`) is unclear.  

**Unresolved Cases:**  
- The failure to install `preview_ready` does not confirm whether it depends on `layout_ready` (already installed) or another unstated component.  
- The instruction to install only missing components for `required_output` (`layout_ready`) may have been violated by installing extraneous components (e.g., `raster_ready`, `preview_ready`), though this was not explicitly prohibited.  

**Rule Applicability:**  
- **Installation Prerequisite Rule:** Installing a component without its prerequisites voids the image.  
- **Minimal Installation Rule:** Only missing components for the required output (`layout_ready`) should be installed.  

**Alternative Explanations:**  
- The `preview_ready` failure could result from a system-specific dependency not outlined in the tools.  
- The `candidate_void` error might reflect a tool-specific constraint, not a logical prerequisite.
</trajectory_skill>

<trajectory_skill id="CU06-R09">


**Provisional Skill:**  
To achieve `pdf_ready`, install components in the order: `runtime`, `glyph`, `font`, `text`, `layout`, then `pdf`. This sequence ensures all prerequisites for `pdf_ready` are met, as evidenced by the trajectory.  

**Observations Establish:**  
- Installing `runtime` first is necessary for subsequent components (e.g., `glyph`, `font`).  
- `pdf_ready` is only achievable after all prior components are installed, as shown in the trajectory.  
- Submission occurs only when `pdf_ready` is confirmed, aligning with the rule that submission requires all requested outputs.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could another order (e.g., skipping `runtime` or rearranging components) still yield `pdf_ready`? The trajectory does not test this, so it remains unverified.  
- **Ruled-Out:** Installing `pdf` without prior components (e.g., `runtime`, `glyph`) would fail, as the trajectory shows `pdf` is only installed after all dependencies are met.  

**Alternative Explanations Preserved:**  
- The required dependencies for `pdf_ready` might involve non-trivial interactions not explicitly documented.  
- The order of installations could vary in other contexts, though the trajectory’s success confirms this sequence works.
</trajectory_skill>

<trajectory_skill id="CU06-R10">


**Provisional Skill:**  
The trajectory establishes that installing `pdf_ready` requires prerequisites not met in the current state. The observed failure of `install_pdf` (status: `candidate_void`, `missing_processing_prerequisite`) confirms that **`pdf_ready` cannot be installed without additional components** beyond `runtime_ready` (starting stock).  

**Tested Rule:**  
- **`install_pdf`** is invalid unless all prerequisites for `pdf_ready` are satisfied. The system rules out the possibility that `runtime_ready` alone suffices, as the installation attempt failed.  

**Untested Possibility:**  
- Whether `pdf_ready` depends on components like `layout_ready` or `export_ready` (not installed in this case) remains unverified. These could be required but were not tested in this instance.  

**Alternative Explanation:**  
The failure might stem from a missing dependency chain (e.g., `font_ready` or `glyph_ready` being prerequisites for `pdf_ready`), but the system does not explicitly link these components in the provided rules. The observed outcome does not confirm or deny this.  

**Supported Rule:**  
- **Install only missing components** for `required_output` (`pdf_ready`). The failure to install `pdf` validates that prerequisites must be explicitly addressed before installation.  

**Unresolved Case:**  
- The exact prerequisites for `pdf_ready` are not fully specified in the rules, leaving ambiguity about which components (e.g., `layout_ready`, `export_ready`) must be installed to enable `pdf_ready`.
</trajectory_skill>

<trajectory_skill id="CU06-R11">


**Provisional Skill:**  
The trajectory confirms that installing components in the order `install_runtime`, `install_glyph`, `install_font`, `install_screen`, and finally `install_preview` successfully achieves `preview_ready` when no initial outputs are available. This sequence aligns with the rule that independent installations may be reordered, and the required output is met via the `install_preview` tool.  

**Observed Conditions:**  
- All components (runtime, glyph, font, screen, preview) are installed sequentially, each time ensuring the prerequisite (component readiness) is met.  
- `preview_ready` is achieved after the final installation, validated by the `submit_installation` step.  

**Un-tested Possibility vs. Ruled-Out Case:**  
- **Un-tested:** Installing `install_preview` before `install_runtime` or other components might also work, as the rules permit reordering of independent installations.  
- **Ruled-Out:** Installing a component already in `available_outputs` (e.g., `runtime_ready` before `install_runtime`) would void the image, but this did not occur in the trajectory.  

**Alternative Explanations:**  
- The success depends on the specific order of installations, not inherent component dependencies.  
- The `submit_installation` step is valid only when all required outputs (e.g., `preview_ready`) are confirmed, which was met in this case.  

**Applicability:**  
This skill applies to work orders requiring `preview_ready` with no initial outputs, leveraging the allowed reordering of independent installations.
</trajectory_skill>

<trajectory_skill id="CU06-R12">


**Provisional Skill:**  
The trajectory demonstrates that installing the `preview_ready` component failed due to a missing prerequisite, as indicated by the `missing_processing_prerequisite` error. The observations confirm that `preview_ready` could not be installed in step 4, despite prior installations of `glyph_ready`, `font_ready`, `text_ready`, and `runtime_ready`.  

**Established Conditions:**  
- The `preview_ready` component requires at least one additional prerequisite (not explicitly listed in available_outputs) to be installed before it can be successfully installed.  
- The `install_preview` tool is supplier-locked and cannot be reattempted after a `candidate_void` due to the single-use rule.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested possibility:** The missing prerequisite for `preview_ready` could be a component like `layout_ready` or `pdf_ready`, which were not installed in this trajectory.  
- **Ruled-out explanation:** The failure is not due to insufficient work units (units remained at 7) or invalid action formatting, as the error explicitly states a prerequisite issue.  

**Alternative Explanations:**  
- The prerequisite for `preview_ready` might be a dependency not explicitly documented in the tool descriptions.  
- The failure could result from a system-level constraint (e.g., ordering of installations) rather than a missing component.  

**Supported Rule:**  
- **Single-use installation:** Installing a component (e.g., `preview_ready`) after a prerequisite failure voids the image and ends the order.  
- **Prerequisite dependency:** `preview_ready` cannot be installed without fulfilling all required dependencies, even if those dependencies are already present in the starting stock.  

**Unresolved Case:**  
The specific prerequisite for `preview_ready` remains unidentified, as no tool in the `available_outputs` list (e.g., `layout_ready`, `pdf_ready`) was installed in this trajectory.
</trajectory_skill>

<trajectory_skill id="CU06-R13">


**Provisional Skill:**  
To achieve the required output `print_ready`, install the components in the sequence: `runtime`, `glyph`, `font`, `text`, `layout`, `raster`, and finally `print`. This sequence ensures all prerequisites are met, allowing the final submission.  

**Observations Establish:**  
- Each component installation in the trajectory is successful (`processing_completed` status).  
- `print_ready` becomes available after installing `print` (step 7).  
- The submission step (step 8) confirms all requested outputs are ready, ending the work order.  

**Un-tested Possibility vs. Ruled Out:**  
- **Un-tested:** Could installing fewer components (e.g., skipping `runtime` or `font`) still achieve `print_ready`?  
- **Ruled Out:** The trajectory shows that all components in the sequence are necessary for success. Skipping any would void the image (per rules), as installation of a ready component or missing prerequisite permanently ends the order.  

**Alternative Explanations:**  
- The required output `print_ready` may depend on implicit dependencies (e.g., `runtime` for system stability).  
- The sequence of installations could be reordered legally, but the trajectory’s success suggests this specific order is validated.  

**Rules Applied:**  
- Install only missing components needed for `required_output` (`print_ready`).  
- Single-use installations: Reinstalling a ready component voids the image.  
- Submit when all requested outputs are ready.
</trajectory_skill>

<trajectory_skill id="CU06-R14">


**Skill Output:**  
The trajectory demonstrates that the `install_print` action failed due to a missing prerequisite, indicating that the **Print component requires the Layout component** to be installed first. The evidence rules out the possibility of installing Print independently, as the system voided the attempt when Layout was not present.  

**Observed Conditions:**  
- The required output `print_ready` was not achieved because the `install_print` action was voided.  
- The available outputs after step 4 included `font_ready`, `glyph_ready`, `runtime_ready`, `screen_ready`, and `text_ready`, but not `layout_ready` or `print_ready`.  
- The failure occurred when `install_print` was attempted, confirming that **Layout is a prerequisite for Print**.  

**Untested Possibility vs. Evidence:**  
- **Untested:** The system might allow `install_print` without `layout_ready` if dependencies are not explicitly defined.  
- **Evidence Rules Out:** The trajectory explicitly voids `install_print` when `layout_ready` is missing, establishing that **Layout is a required prerequisite** for Print.  

**Alternative Explanations:**  
- The failure could be due to a misconfiguration in the system, but the trajectory’s consistent voiding of `install_print` without Layout strongly supports the dependency rule.  
- The user’s steps omitted `install_layout`, which is necessary for `print_ready` to be achieved.  

**Supported Rule:**  
Install `layout_ready` before `print_ready` to ensure the Print component is valid.
</trajectory_skill>

<trajectory_skill id="CU06-R15">


**Provisional Skill:**  
To achieve `raster_ready`, install components in the sequence: `runtime`, `glyph`, `font`, `text`, `layout`, then `raster`. Submit after all required outputs are ready.  

**Observations Established:**  
- Installing `raster` is the final step before submission, confirming it is the required output.  
- Each installation step (e.g., `runtime`, `glyph`, etc.) is successful and adds to `available_outputs`, indicating no irreversible failures.  
- The required output (`raster_ready`) is achieved only after installing all preceding components, suggesting dependency on prior installations.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `raster_ready` be achieved without installing `runtime`, `glyph`, or other components? The trajectory shows these are necessary, but no evidence rules this out definitively.  
- **Ruled Out:** Installing `raster` without prior components (e.g., `runtime`) would void the image, as per the "installation with missing prerequisite" rule. The trajectory’s success confirms prior installations are required.  

**Alternative Explanations Preserved:**  
- The sequence of installations may not be strictly linear; other valid orders could exist if dependencies are met.  
- The required output might depend on implicit interactions between components, not explicitly stated in the rules.  

**Rules Applicable:**  
- Install only missing components needed for `required_output` (here, `raster_ready`).  
- Submit when all requested outputs are ready.  
- Installation is single-use; voiding the image occurs if a prerequisite is missing.
</trajectory_skill>

<trajectory_skill id="CU06-R16">


**Provisional Skill:**  
The required output `raster_ready` must be explicitly installed via the `install_raster` tool. Observations confirm that the task failed because the required output was not achieved, despite installing other components (e.g., `install_print`). The failure was attributed to a missing prerequisite for `install_print`, but this does not establish a dependency chain between other components and `raster_ready`.  

**Observed Conditions:**  
- The starting stock includes `runtime_ready`.  
- The trajectory attempted to install non-target components (`glyph`, `font`, `text`, `layout`, `screen`, `print`) but never `raster`.  
- The final failure was due to a prerequisite error in `install_print`, not the lack of `raster_ready`.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `install_print` or other components indirectly enable `raster_ready`? The evidence does not confirm or deny this.  
- **Ruled-Out:** Installing non-target components (e.g., `install_print`) does not guarantee `raster_ready` is achieved. The required output must be directly installed.  

**Alternative Explanations:**  
- The task’s failure may stem from a misalignment between the required output (`raster_ready`) and the installed components.  
- The `install_print` failure could have been resolved by ensuring its prerequisites were met, but this is unrelated to `raster_ready`.  

**Rule:**  
Install `raster_ready` directly via `install_raster` to satisfy the required output. Do not rely on indirect dependencies or unrelated component installations.
</trajectory_skill>

<trajectory_skill id="CU06-R17">


**Provisional Skill:**  
The trajectory establishes that installing components in the sequence `runtime`, `glyph`, `font`, and finally `screen` ensures `screen_ready` is achieved. This sequence aligns with the requirement to install missing components for `screen_ready` while reusing available outputs.  

**Observations:**  
- Each installation step (runtime, glyph, font, screen) is successful, with no irreversible failures.  
- After installing `screen`, `screen_ready` is added to `available_outputs`, confirming completion.  
- The final `submit_installation` action is valid when all required outputs are ready.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `screen_ready` be achieved by installing `screen` first (without prior components)? The trajectory does not test this, but the rules explicitly state that installing a component with missing prerequisites voids the image.  
- **Ruled-Out:** Installing `screen` without `runtime`, `glyph`, or `font` is invalid, as the trajectory shows that such an attempt would void the image (per the "installation single-use" rule).  

**Alternative Explanations:**  
- The sequence may depend on implicit dependencies (e.g., `runtime` enabling `glyph` or `font`), but the trajectory does not explicitly state these.  
- Other installation orders (e.g., `font` before `glyph`) could theoretically work, but the trajectory does not test them.  

**Supported Rules:**  
- Install only missing components for `required_output` (`screen_ready`).  
- Reuse available outputs (e.g., `runtime_ready` after installation).  
- Submit when all requested outputs are ready.  
- Installing a component with missing prerequisites voids the image.
</trajectory_skill>

<trajectory_skill id="CU06-R18">


**Provisional Skill:**  
The trajectory demonstrates that installing components unrelated to the required output (`screen_ready`) can fail due to missing prerequisites, even if those components are not part of the target goal. The observed failure of `install_pdf` (step 4) was caused by a missing prerequisite (likely `layout_ready` or another dependency), which is not explicitly tied to the required output. This highlights that **installing non-target components risks voiding the work order** if prerequisites are unmet, even if the target component (`screen_ready`) is not yet installed.  

**Observed Conditions:**  
- `glyph_ready` and `font_ready` were successfully installed, but `screen_ready` remained uninstalled.  
- `install_pdf` failed with a `missing_processing_prerequisite` error, voiding the work order.  
- The required output (`screen_ready`) was never installed, despite the task’s goal.  

**Untested Possibility vs. Evidence:**  
- **Tested:** Installing non-target components (e.g., `pdf`) leads to failure if prerequisites are missing.  
- **Untested:** Installing `screen_ready` directly (the required output) might succeed without dependencies, but this was not attempted in the trajectory.  

**Alternative Explanations:**  
- The failure could be due to a missing prerequisite for `install_pdf` (e.g., `layout_ready`), not directly tied to the required output.  
- The task’s failure might also stem from prioritizing incorrect components over the required `screen_ready`.  

**Rules Preserved:**  
- Installation of a component already ready or with missing prerequisites voids the image.  
- Only required outputs (`screen_ready`) should be installed to complete the task.  
- Non-target installations risk failure unless their prerequisites are met.
</trajectory_skill>

<trajectory_skill id="CU06-R19">


**Provisional Skill:**  
The required output `text_ready` is achieved by installing the `text` component after installing `runtime`, `glyph`, and `font` in sequence. Each installation step is validated by the system, and the final submission is accepted when all dependencies (as per the trajectory) are met.  

**Observations Establish:**  
- Installing components in the order `runtime → glyph → font → text` ensures `text_ready` is produced without violating single-use installation rules.  
- The system confirms success when all required outputs are available, even if intermediate steps are not explicitly tied to dependencies (e.g., `text` is installed after `font`, but no explicit dependency is stated in the rules).  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Installing `text` before `font` (e.g., `runtime → glyph → text → font`) might also work, as the rules allow independent reordering of installations.  
- **Ruled Out:** Installing `text` without first installing `font` would void the image, as the trajectory shows `text` is only valid after `font` is installed (though this is not explicitly stated in the rules).  

**Alternative Explanations:**  
- The success of the trajectory could depend on the order of installations, even if no explicit dependencies are defined.  
- The system may prioritize `text` as the final output, but this is not guaranteed without further evidence.  

**Rules Preserved:**  
- Install only missing components needed for `text_ready`.  
- Reuse supplied outputs; installations are single-use.  
- Submit when all requested outputs are ready.
</trajectory_skill>

<trajectory_skill id="CU06-R20">


**Provisional Skill:**  
The trajectory establishes that installing a component without its prerequisites voids the work image and ends the order. The evidence rules out the possibility of installing `raster_ready` without prior dependencies, as the system explicitly voided the candidate in step 4. An untested possibility is whether alternative pathways (e.g., bypassing `raster_ready`) could achieve the required output `text_ready` without violating rules. However, the observed steps confirm that `text_ready` was successfully installed in step 3, satisfying the target.  

**Key Rules:**  
- Installation of a component requires all prerequisites to be met; otherwise, the image is voided.  
- `text_ready` is achievable via `install_text` alone, as demonstrated in step 3.  
- Attempting to install `raster_ready` without dependencies is invalid and terminates the order.  

**Unresolved Cases:**  
- Whether `raster_ready` is indirectly required for `text_ready` (untested).  
- If alternative components (e.g., `preview_ready`) could replace `raster_ready` without violating dependencies.  

**Alternative Explanations:**  
The failure in step 4 was not due to a missing `text_ready` but a failed `raster_ready` install, which was unnecessary for the task. The system’s rules prioritize prerequisite checks over redundant installations.
</trajectory_skill>