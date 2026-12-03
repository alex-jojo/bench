# Plan the shortest valid work order

Start with `starting_stock` and reuse outputs reported by successful calls. Work backward from the requested target, adding only missing prerequisites. Run each needed station once, after all its inputs are available, then use the specified submission tool. The minimum is one call per missing operation plus one submission; skip routine `inspect` calls. Never probe a prerequisite by attempting a station: a missing input or repeated operation scraps the workpiece.

## Processing dependencies

Names below stand for their `output:<name>` outputs.

- **Independent starters:** `treat_core`, `activate_joint`, and `calibrate_bench` each ran on empty stock (R01, R03, R06).
- **Core and joint branches:** `form_core` requires `treat_core`; `shape_joint` requires `activate_joint`. Each worked with its prerequisite as the only supplied output (R02, R04). Calibration and progress on the other branch did not substitute for the missing input (R11, R12).
- **Assembly:** `assemble_unit` needs **both** `form_core` and `shape_joint`. Omitting either caused scrap (R13, R14). Calibration is not an assembly input: assembly succeeded without it (R05, R16), and calibration ran both before and after assembly in successful Nova orders (R10, R09).
- **Tuning:** `tune_unit` needs **both** `assemble_unit` and `calibrate_bench`. Omitting either caused scrap (R15, R16); both together supported success (R09).
- **Packaging:** `package_unit` needs `tune_unit`. It failed with every other output present (R17) and succeeded after tuning (R08).

## Stop at the requested scope

- **Local:** Require only the named output; submit with `finish_work_order`.
- **`product-luma`:** Complete the assembly chain, then `finish_work_order`. No calibration, tuning, or packaging is needed. Assembly was sufficient with its upstream outputs (R05); calibration did not substitute for assembly (R18).
- **`product-nova`:** Complete the tuning chain, then `finish_work_order`. No packaging is needed (R07, R09, R10); assembly plus calibration without tuning was rejected (R19).
- **Delivery:** Complete the packaging chain, then `deliver`. The tuned but unpackaged product was rejected (R20); the packaged product was accepted (R08).

**Unresolved for sparse stock:** The records establish these chains but do not isolate redundant direct inputs. Assembly may also check treated core or activated joint; tuning and packaging may also check earlier outputs. Likewise, each product acceptance rule may explicitly list upstream outputs in addition to its endpoint. These alternatives make no difference when supplied downstream outputs come with their upstream outputs, as in the records. If stock lists a downstream output without its ancestors, do not assume those ancestors are available or that the endpoint alone guarantees acceptance.