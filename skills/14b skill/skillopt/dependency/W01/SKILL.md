

**Core Processing Dependencies**
| Operation | Required Inputs | Terminal Cause if Missing |
|----------|------------------|--------------------------|
| assemble_unit | form_core, shape_joint | missing_processing_prerequisite |
| shape_joint | activate_joint | missing_processing_prerequisite |
| form_core | treat_core | missing_processing_prerequisite |
| tune_unit | assemble_unit | missing_processing_prerequisite |
| package_unit | assemble_unit | missing_processing_prerequisite |
| deliver | package_unit | missing_processing_prerequisite |

**Product Acceptance Rules**
| Product Type | Required Outputs | Required Output Count |
|--------------|------------------|----------------------|
| product-luma | form_core, treat_core, activate_joint, shape_joint, assemble_unit | 5 |
| product-nova | form_core, activate_joint, shape_joint, assemble_unit, tune_unit | 5 |

**State Transitions**
| Step Sequence | Prerequisite | Output Produced |
|----------------|----------------|------------------|
| treat_core → form_core | treat_core | form_core |
| form_core → shape_joint | form_core | shape_joint |
| shape_joint → calibrate_bench | none | calibrate_bench |
| activate_joint → shape_joint | activate_joint | shape_joint |
| activate_joint → form_core | activate_joint | form_core |

**Processing Execution Rules**
- Required outputs not in starting_stock must be generated via their corresponding processing tool
- Processing steps are single-use: repeating a completed operation scrapps the workpiece (R01, R05)
