<trajectory_skill id="CU12-R04">


### Provisional Skill: Font Installation Dependency  
**Supported Rules:**  
- **Install Font** requires prior installation of **Glyph** and **Text** components.  
- **Independent installations** (e.g., Runtime, Preview) can be performed in parallel but do not affect Font installation.  
- **PDF installation** failed due to a missing prerequisite, which is **not** explicitly tied to Font installation.  

**Observations:**  
- The trajectory successfully achieved `font_ready` after installing `glyph_ready` and `text_ready`, confirming their dependency.  
- The failure of `install_pdf` (due to a "missing_processing_prerequisite") does not invalidate the Font installation sequence.  
- The starting stock included `runtime_ready`, which was not required for Font installation.  

**Unresolved Cases:**  
- The exact prerequisite for PDF failure remains unspecified (could involve Layout, Export, or other components).  
- No evidence confirms whether work units or resource limits caused the PDF failure.  

**Alternative Explanations:**  
- PDF failure might depend on a prerequisite not listed in the tools (e.g., a hidden component or external resource).  
- The sequence of installations (e.g., Text before Font) might not be strictly required, but the observed success supports it.  

**Applicability:**  
This skill applies to tasks requiring Font installation, but PDF-related failures must be addressed separately.
</trajectory_skill>

<trajectory_skill id="CU12-R09">


### Provisional Skill: PDF Installation as Final Required Output  
**Supported Rules:**  
1. **Install PDF Component:** The `install_pdf` tool must be executed to produce `pdf_ready`, which is the explicitly required output. This is confirmed by the trajectory's final step (Step 5) and successful submission (Step 6).  
2. **Independent Installations May Be Reordered:** The trajectory installs non-PDF components (`runtime`, `glyph`, `font`, `layout`) before `pdf_ready`, but the common instructions permit reordering independent installations. No dependency between these components and `pdf_ready` is explicitly established.  

**Observations:**  
- The `pdf_ready` output is added in Step 5, and submission succeeds in Step 6, confirming it as the critical deliverable.  
- Other components (e.g., `runtime`, `font`) are installed but not required for the final outcome, suggesting they are optional or prerequisites for other workflows not tied to this task.  

**Unresolved Cases:**  
- **Dependency Uncertainty:** The trajectory does not confirm whether `pdf_ready` depends on prior components (e.g., `layout`, `font`). While the installation order is valid under the "independent installations" rule, dependencies could exist in other scenarios.  
- **Alternative Paths:** Installing `pdf_ready` directly without intermediate components might also succeed, but this is untested in this instance.  

**Evidence Rules Out:**  
- Installing `pdf_ready` without prior components is not invalid here, as the trajectory’s success demonstrates that intermediate steps are optional.  
- No irreversible failures occurred, so the sequence of installations is valid under the given rules.  

**Applicability:**  
This skill applies to work orders requiring `pdf_ready` as the sole deliverable, where other components are either optional or part of unrelated workflows. Reordering installations is permissible, but dependencies must be validated in new contexts.
</trajectory_skill>

<trajectory_skill id="CU12-R12">


### Provisional Skill: Preview Installation Prerequisites  
**Supported Rules:**  
- **Preview requires specific prerequisites** (e.g., Layout, Text, or other components) to be installed before it can be successfully applied.  
- **Missing prerequisites void the installation** (e.g., attempting to install `preview_ready` without required components results in a `candidate_void` failure).  
- **Independent installations may be reordered**, but dependencies must be resolved before final submission.  

**Applicability:**  
- This rule applies when the target output (`preview_ready`) fails due to a `missing_processing_prerequisite` error.  
- It applies to workflows where `preview_ready` is a required output, and prior steps install components like `text_ready`, `font_ready`, or `glyph_ready` but omit critical dependencies.  

**Unresolved Cases:**  
- **Uncertain dependencies:** The exact prerequisites for `preview_ready` are not explicitly defined in the evidence. While `text_ready` was installed, the failure suggests additional components (e.g., `layout_ready`, `export_ready`, or `raster_ready`) may be required.  
- **Alternative explanations:** The failure could stem from untested dependencies (e.g., `layout_ready` or `runtime_ready` conflicts) or resource constraints (e.g., insufficient work units).  

**Observations:**  
- The trajectory shows `preview_ready` failed after installing `text_ready`, `font_ready`, and `glyph_ready`, but no `layout_ready` or other potential dependencies.  
- The `candidate_void` error confirms the installation attempt was irreversible, ruling out retries or reordering without resolving prerequisites.  

**Action Guidance:**  
- Always inspect available outputs (`available_outputs`) before installing `preview_ready` to verify all prerequisites are met.  
- Prioritize installing components like `layout_ready` or `export_ready` if they are suspected dependencies.  
- Avoid installing `preview_ready` without confirming its dependencies are fulfilled to prevent voiding the image.  

**Note:** This skill does not establish an "always" rule but highlights a pattern where missing prerequisites lead to failure. Alternative explanations (e.g., resource limits) remain possible but are not ruled out by the evidence.
</trajectory_skill>

<trajectory_skill id="CU12-R13">


### Provisional Skill: Sequential Component Installation for Print Readiness  
**Supported Rules:**  
1. **Prerequisite Installation Order:** Components must be installed in a sequence that ensures all dependencies for `print_ready` are met. The observed trajectory installs `runtime`, `glyph`, `font`, `text`, `raster`, and finally `print` before submission. This suggests a dependency chain where earlier components (e.g., `runtime`, `font`, `text`) are foundational for later steps.  
2. **Independent Reordering:** While the example uses a specific order, the common instructions allow reordering of independent installations. However, the observed success implies that certain components (e.g., `raster`, `text`) may indirectly support `print_ready` through intermediate outputs.  
3. **Submission Condition:** `submit_installation` is valid only when all required outputs (including `print_ready`) are in `available_outputs`.  

**Unresolved Cases:**  
- **Dependency Scope:** The evidence does not explicitly confirm whether `print_ready` depends on all prior components (e.g., `raster`, `text`) or if some are optional. Alternative explanations exist (e.g., `print` could require only `runtime` and `font`).  
- **Work Unit Management:** The trajectory uses 6 work units (starting at 11, ending at 5). While the example avoids overuse, the skill does not specify optimal work unit allocation.  

**Tested Possibility:**  
- Installing `print` after `raster`, `text`, and `font` works in this case.  
**Ruled Out:**  
- Installing `print` before `runtime` or `font` would violate the observed sequence, as it would leave prerequisites unmet.  

**Alternative Explanations:**  
- The order might prioritize component availability rather than strict dependencies. For example, `raster` and `text` could be installed independently of `print` but still contribute to the final output.  

**Applicability:**  
This skill applies to work orders requiring `print_ready`, but the exact component sequence may vary based on hidden dependencies or resource constraints.
</trajectory_skill>

<trajectory_skill id="CU12-R14">


### Provisional Skill: Print Installation Requires Preview Component  
**Supported Rules:**  
- **Dependency Rule:** The `install_print` tool requires the `preview_ready` component to be installed before it can be successfully applied. This is inferred from the failure of `install_print` in the trajectory, which occurred despite the presence of `text_ready`, `layout_ready`, `font_ready`, `glyph_ready`, and `runtime_ready`.  
- **Prerequisite Validation:** The system voids the candidate image when a required prerequisite is missing, as evidenced by the `missing_processing_prerequisite` error during `install_print`.  

**Observations:**  
- The trajectory installs `text_ready` (step 4) but does not include `preview_ready` in the available outputs before attempting `install_print` (step 5).  
- The failure of `install_print` confirms that `preview_ready` is a prerequisite for `print_ready`.  

**Unresolved Cases:**  
- **Alternative Dependency Chains:** The trajectory does not test whether other components (e.g., `layout_ready`, `font_ready`) could also be prerequisites for `print_ready`.  
- **Implicit vs. Explicit Dependencies:** The system may enforce dependencies not explicitly listed in the tool descriptions, such as `preview_ready` being a hidden prerequisite for `print_ready`.  

**Untested Possibility:**  
- The `install_print` tool might depend on components beyond `preview_ready`, such as `export_ready` or `raster_ready`, which were not tested in this instance.  

**Evidence Rules Out:**  
- The absence of `preview_ready` directly correlates with the failure of `install_print`, ruling out the possibility that `print_ready` could be installed independently of `preview_ready` in this context.  

**Note:** This skill is provisional and applies only to the observed conditions in this instance. A single example cannot establish an always/never rule.
</trajectory_skill>