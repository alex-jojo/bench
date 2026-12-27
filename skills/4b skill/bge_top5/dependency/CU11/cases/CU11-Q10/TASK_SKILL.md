<trajectory_skill id="CU11-R01">


**Provisional Skill:**  
The trajectory demonstrates that installing components in the order `install_runtime`, `install_glyph`, `install_font`, `install_layout`, `install_pdf`, and finally `install_export` ensures the `export_ready` output is achieved. This sequence aligns with the rule that components must be installed in an order that satisfies dependencies (though no explicit dependency graph is provided). The success of this path confirms that installing all components (except `export_ready`) first allows the final export to be validated.  

**Observations:**  
- The `export_ready` output is achieved only after installing all other components (`runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`).  
- Each installation step consumes one work unit and reduces remaining calls, with no irreversible failures.  
- The `submit_installation` tool is used only when all required outputs (`export_ready`) are confirmed ready.  

**Tested vs. Untested Possibilities:**  
- **Ruled out:** Installing `export_ready` without prior components (e.g., `install_export` alone) would fail, as the trajectory shows that the `export_ready` is only produced after all other components are installed.  
- **Untested:** Alternative sequences (e.g., installing `install_font` before `install_glyph`) could theoretically work, but the trajectory does not explore them. The rules allow independent installations, so such orders might be valid, though the evidence does not confirm or refute them.  

**Alternative Explanations:**  
- The success of the trajectory may depend on the specific order of installations, but the rules permit reordering.  
- The `export_ready` output might rely on implicit dependencies (e.g., `pdf_ready` or `layout_ready`) not explicitly stated in the tools, though the trajectory confirms their installation.  

**Key Rule:**  
Install all required components (except the final target) first to enable the final output, adhering to the single-use installation constraint.
</trajectory_skill>

<trajectory_skill id="CU11-R09">


**Provisional Skill:**  
The trajectory establishes that installing components in the sequence `install_runtime`, `install_glyph`, `install_font`, `install_layout`, and finally `install_pdf` reliably achieves the required output `pdf_ready` when all prerequisites are met. This sequence is validated by the successful progression of available outputs and the final submission acceptance.  

**Observed Conditions:**  
- Each installation step is successful and irreversible, with no voiding of the image.  
- The required output `pdf_ready` is achieved only after all preceding components (`runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`) are installed.  
- The submission is accepted when `pdf_ready` is present, confirming the fulfillment of the work order.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Installing `install_pdf` before `install_layout` or other components (e.g., `install_font` or `install_glyph`) might still work if prerequisites are met, but this is not confirmed by the trajectory.  
- **Ruled-Out:** Installing `install_pdf` without prior installation of `install_layout`, `install_font`, or `install_glyph` would void the image, as the trajectory explicitly shows these dependencies are required for success.  

**Alternative Explanations:**  
- The order of installations may be reordered legally (per rules) as long as dependencies are satisfied.  
- The trajectory’s success does not preclude other valid paths, but the evidence only confirms this specific sequence.  
- Work units and calls are managed efficiently, but the exact allocation is not detailed in the observations.
</trajectory_skill>

<trajectory_skill id="CU11-R11">


**Provisional Skill:**  
Install components in sequence starting with `install_runtime`, followed by `install_glyph`, `install_font`, `install_layout`, `install_pdf`, `install_screen`, and finally `install_preview` to achieve `preview_ready`. This sequence ensures all prerequisites are met without voiding the image, as each component is installed only when unready.  

**Observations Establish:**  
- Installing components in this order guarantees `preview_ready` is achieved with minimal calls.  
- Each installation step reduces work units and progresses toward the required output.  
- The submission step confirms success when all required outputs (including `preview_ready`) are ready.  

**Un-tested Possibility:**  
Could `install_preview` be installed first (before other components) without voiding the image? The trajectory does not test this, as the required output is `preview_ready`, but the sequence of installations may depend on implicit dependencies not explicitly stated.  

**Evidence Rules Out:**  
Installing a component that is already ready (e.g., `runtime_ready` before `install_runtime`) would void the image, but this did not occur in the trajectory. The sequence ensures no such errors.  

**Alternative Explanation:**  
The trajectory may implicitly assume that `preview_ready` requires prior installations (e.g., `install_runtime`, `install_layout`), but this is not explicitly stated in the rules. The skill preserves this ambiguity while aligning with the observed success.
</trajectory_skill>

<trajectory_skill id="CU11-R12">


**Skill Output:**  
The trajectory demonstrates that installing the `preview_ready` component failed due to a missing prerequisite, as indicated by the `candidate_void` outcome. Observations confirm that `glyph_ready`, `font_ready`, `text_ready`, and `runtime_ready` were successfully installed, but `preview_ready` could not be achieved.  

**Supported Rules:**  
1. **Prerequisite Dependency:** Installing `preview_ready` requires components not explicitly listed in the available_outputs (e.g., `layout_ready` or `export_ready`), as the failure occurred despite installing `glyph`, `font`, and `text`.  
2. **Single-Use Installation:** Installing a component that is already ready or lacks prerequisites voids the image, as seen when `preview_ready` could not be completed.  

**Un tested Possibility:**  
The `preview_ready` installation might depend on an unstated component (e.g., `layout_ready` or `export_ready`) not included in the available_outputs, which could be resolved by installing additional components.  

**Evidence-Ruled-Out Case:**  
The failure to install `preview_ready` confirms that it cannot be achieved without its prerequisites, even when other components are installed. Alternative explanations (e.g., work unit exhaustion) are ruled out by the remaining work units (7 after the failed step).  

**Resolution Path:**  
To achieve `preview_ready`, the missing prerequisite must be identified and installed. The current trajectory ends due to the voided candidate, but future steps could involve installing additional components (e.g., `layout_ready` or `export_ready`) to satisfy dependencies.
</trajectory_skill>

<trajectory_skill id="CU11-R17">


**Provisional Skill: Screen Installation Sequence**  
The observations establish that installing components in the order **runtime**, **glyph**, **font**, **layout**, **pdf**, and finally **screen** achieves the required output **screen_ready**. Each installation step is successful, and the sequence ensures all intermediate components are available before screen is installed.  

**Rules Applicable**:  
1. **Component Dependency**: The required output **screen_ready** depends on prior installations of **runtime**, **glyph**, **font**, **layout**, and **pdf**.  
2. **Single-Use Installation**: Each component is installed once, as reinstallation is prohibited.  
3. **Submission Condition**: **submit_installation** is triggered only when all requested outputs (including **screen_ready**) are ready.  

**Unresolved Cases**:  
- **Alternative Paths**: The trajectory does not test whether **screen_ready** could be achieved without installing all prior components. However, the evidence rules out this possibility, as the required output is only achieved via the full sequence.  
- **Prerequisite Order**: The order of installations (e.g., **runtime** first) is inferred from the trajectory but not explicitly defined in the rules.  

**Alternative Explanations**:  
- **Screen Independence**: While the trajectory shows **screen_ready** is installed after other components, the rules do not explicitly state that these components are prerequisites. However, the success of the task supports the hypothesis that they are required.  
- **Work Unit Constraints**: The trajectory uses 5 work units (initial 11 → 5 remaining), but the rules do not specify how work units affect dependency resolution.  

**Supported Conclusion**: The correct sequence of installations is necessary to achieve **screen_ready**, and deviations (e.g., skipping components) would void the image.
</trajectory_skill>