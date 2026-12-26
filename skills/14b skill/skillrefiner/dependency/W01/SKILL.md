---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Starting Stock and Prerequisites
- **treat_core** requires no prerequisites if starting_stock contains a core-ready for treatment (W01/R01). 
- **form_core** requires no prerequisites even if **treat_core** is present in starting_stock (W01/R02). 
- **assemble_unit** requires **form_core** as a prerequisite (W01/R13-14). 
- **tune_unit** requires **assemble_unit** and additional untested prerequisites (W01/R15-16). 
- **package_unit** requires **assemble_unit** and additional untested prerequisites (W01/R17). 
- **calibrate_bench** is standalone (W01/R06). 

## Successful Operations
- **activate_joint** produces **output:activate_joint** directly (W01/R03). 
- **shape_joint** requires **output:activate_joint** (from starting_stock or prior activation) to produce **output:shape_joint** (W01/R04, R07). 
- **assemble_unit** requires **output:shape_joint** (W01/R05, R07). 
- **tune_unit** requires **output:assemble_unit** (W01/R07). 
- **product-nova** requires **form_core**, **activate_joint**, **shape_joint**, **assemble_unit**, **calibrate_bench**, and **tune_unit** in sequence (W01/R07, R09-10). 
- **product-luma** requires **form_core**, **activate_joint**, **shape_joint**, and **assemble_unit** (W01/R05). 
- **calibrate_bench** is optional unless explicitly required by a target (W01/R06). 

## Rejected Operations
- **assemble_unit** fails if **form_core** is untested (W01/R13-14). 
- **tune_unit** fails despite **form_core**/**treat_core** availability (W01/R15-16). 
- **package_unit** fails despite **activate_joint**/**calibrate_bench**/**assemble_unit** completion (W01/R17). 
- **product-luma** requires **form_core**, **activate_joint**, **shape_joint**, and **assemble_unit**; missing any rejects the target (W01/R18). 
- **product-nova** requires **form_core**, **activate_joint**, **shape_joint**, **assemble_unit**, **calibrate_bench**, and **tune_unit**; missing any rejects the target (W01/R19). 
- **delivery** requires **package_unit** output (W01/R20). 

## Terminal Acceptance
- **finish_work_order** or **deliver** ends the order. 
- **product-nova** requires **form_core**, **activate_joint**, **shape_joint**, **assemble_unit**, **calibrate_bench**, **tune_unit** (W01/R07, R09-10). 
- **product-luma** requires **form_core**, **activate_joint**, **shape_joint**, **assemble_unit** (W01/R05). 
- **delivery** requires **package_unit** (W01/R20). 
- **treat_core** is optional if starting_stock contains a core-ready for treatment (W01/R01). 
- **calibrate_bench** is optional unless explicitly required by a target (W01/R06). 

## Key Observations
- **Cluster 102** (assemble_unit requires form_core) is supported by W01/R13-14. 
- **Cluster 103** (tune_unit, package_unit require untested prerequisites) is supported by W01/R15-17. 
- **Cluster 100** (delivery requires package_unit) is supported by W01/R20. 
- **Cluster 0** (product-nova requires form_core first) is supported by W01/R09-10. 
- **Cluster 2** (shape_joint requires activate_joint) is supported by W01/R04, R07. 
- **Cluster 1** (form_core/treat_core independence) is supported by W01/R01-02.