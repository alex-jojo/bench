---
name: plan-stock-aware-work-orders
description: |
  Complete local, product, and delivery orders in the fewest safe calls by planning backward from acceptance, reusing available outputs, and selecting evidence that matches the target and stock.
---

# Plan Stock-Aware Work Orders

## Purpose
Build a minimal, legal plan from the order’s acceptance requirements and the outputs already available. Delegate to lower-level skills for verified routes or for evidence about what remains unresolved.

## When to Use
Use for local, product, or delivery orders when processing is single-use and an invalid processing attempt can scrap the only workpiece.

## Inputs / Expected Context
- The named local output or the full product or delivery acceptance rule, plus the specified submission tool.
- `starting_stock`, outputs reported by successful processing, known completed operations, and remaining work units.
- The applicable station rules and any recorded routes or traces that match the target and starting stock.

## Workflow
1. **Check acceptance against the current state.** A local order needs its named output. A product or delivery order needs every output in its own acceptance rule. Count both stocked and successfully produced outputs as available. If acceptance is already satisfied, submit directly.
2. **Select evidence by target and stock.** Follow a verified route when it matches the order and starting state. Use partial traces to establish legal prefixes, rule out insufficient states, or narrow what remains. A legal prefix may include unnecessary processing; do not replay it wholesale. An inferred continuation is not a verified route.

   **Local orders — verified routes**

   [reuse skill: dependency-w01-r01 | when: treated core is the local target and is stocked or no listed outputs are stocked | provides: direct submission or a verified treatment route]

   [reuse skill: dependency-w01-r02 | when: formed core is the local target and only treated core is stocked | provides: a verified forming route from treated stock]

   [reuse skill: dependency-w01-r03 | when: activated joint is the local target and is stocked or no listed outputs are stocked | provides: direct submission or a verified activation route]

   [reuse skill: dependency-w01-r04 | when: shaped joint is the local target and only activated joint is stocked | provides: a verified shaping route from activated stock]

   [reuse skill: dependency-w01-r06 | when: calibrated fixture is the local target and is stocked or no listed outputs are stocked | provides: direct submission or a verified calibration route]

   **Local orders — partial evidence**

   [reuse skill: dependency-w01-r11 | when: formed core is the local target and only activated joint is stocked | provides: an insufficient input set and a bound on the missing prerequisite]

   [reuse skill: dependency-w01-r12 | when: shaped joint is the local target and only treated core is stocked | provides: evidence excluding calibration and forming from the minimum route]

   [reuse skill: dependency-w01-r13 | when: local assembly starts without listed outputs | provides: legal steps and bounds on the missing assembly input]

   [reuse skill: dependency-w01-r14 | when: local assembly starts with only treated core | provides: evidence distinguishing forming from treatment, excluding calibration, and bounding the unresolved assembly input]

   [reuse skill: dependency-w01-r15 | when: local tuning starts without listed outputs | provides: a legal prefix and bounds on the unresolved tuning prerequisite]

   [reuse skill: dependency-w01-r16 | when: local tuning starts with formed and treated core | provides: a legal prefix and evidence narrowing the missing tuning input to calibration or packaging]

   [reuse skill: dependency-w01-r17 | when: local packaging starts with formed and treated core | provides: a verified prefix and an untested continuation that includes tuning]

   **Product orders**

   [reuse skill: dependency-w01-r05 | when: Luma is the target and only treated core is stocked | provides: a verified minimum-call Luma route]

   [reuse skill: dependency-w01-r18 | when: Luma is the target and only activated joint is stocked | provides: evidence that calibration is unnecessary and the recorded output set is insufficient]

   [reuse skill: dependency-w01-r07 | when: Nova is the target and formed core, treated core, and calibration are stocked | provides: a verified minimum-call Nova route]

   [reuse skill: dependency-w01-r09 | when: Nova is the target and only treated core is stocked | provides: a verified minimum-call Nova route that includes tuning]

   [reuse skill: dependency-w01-r10 | when: Nova is the target and no listed outputs are stocked | provides: a verified minimum-call Nova route from blank stock]

   [reuse skill: dependency-w01-r19 | when: Nova is the target and only activated joint is stocked | provides: a legal prefix and evidence that assembly does not complete the order]

   **Delivery orders**

   [reuse skill: dependency-w01-r08 | when: delivery starts with formed core, treated core, and activated joint | provides: a verified minimum-call delivery route]

   [reuse skill: dependency-w01-r20 | when: delivery starts with only activated joint | provides: a verified prefix and an inferred completion that includes packaging]

3. **Work backward through the missing outputs.** Identify the producer of each missing acceptance output and account for its confirmed inputs. Stop tracing a branch once its output is available, count shared prerequisites once, and omit operations outside the plan. Check that the remaining work units cover the missing processing, and reserve one call for submission.
4. **Run only necessary, confirmed steps.** Use the verified sequence unless the rules or evidence support a different legal order. Run each needed operation once and update the known state from its successful response. Inspect only when uncertainty about outputs, completed operations, or work units affects the next decision.
5. **Verify and submit once.** Compare the current outputs with the full acceptance requirement, then use the specified submission tool.

## Verification
Before each processing call, confirm that the output is missing, the operation has not already been completed, all required inputs are available, and at least one work unit remains. A matching verified route establishes that the recorded input state was sufficient even if the exact prerequisite list is unknown. Before submission, check every acceptance output explicitly. Neither a successful last processing step nor a call count matching a recorded minimum proves readiness.

## Constraints / Guardrails
- A successful operation rules out outputs absent at that step as prerequisites in that context; it does not prove that every present output was required. A legal sequence is not a dependency chain. Acceptance proves the final set was sufficient, not which outputs were checked directly rather than needed for processing.
- A missing-input failure proves only that the recorded set was insufficient. Terminal counts can bound what is missing, but identify a specific output only when the evidence leaves no alternative. Confirm that any evidence borrowed from a different target or stock state applies before relying on it.
- Inspection reports state, not hidden prerequisites. Never probe by processing, repeat completed processing, or run extra stations as a hedge. Every attempt costs a call; missing inputs or repeated processing scrap the workpiece, and processing without work units makes no progress. Submission ends the order even if rejected.

## Output
An acceptance-ready workpiece submitted with the specified tool using only necessary processing and no redundant inspections. If the evidence does not establish a safe completion, identify the unresolved prerequisite or acceptance requirement without risking the workpiece.
