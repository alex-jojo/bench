

The installation sequence must start with install_runtime, followed by install_glyph, install_font, install_layout, and the required_output must be the final installed component before submission.

If the required_output is installed and is the last component in the sequence (install_runtime, install_glyph, install_font, install_layout, required_output), then submit_installation is accepted.

### Required Output Dependency Rule
The installation of a component Y to achieve required_output Z is only valid if Y's prerequisites are all installed and present in available_outputs.

**Conditions**: 
- Z is the required_output
- Y is the component being installed to achieve Z
- Y's prerequisites are not all in available_outputs

**Effect**: 
- Installation of Y is rejected
- Work_order_ended is set to true
- Candidate_voided is set to true

### Installation Prerequisite Rule
If the installation of component X is attempted and X's required prerequisites are not all present in available_outputs, the installation is invalid and voids the image.

**Conditions**: 
- X is a component to be installed
- X's prerequisites (as defined by system rules) are not all in available_outputs

**Effect**: 
- Installation attempt is rejected
- Work_order_ended is set to true
- Candidate_voided is set to true
