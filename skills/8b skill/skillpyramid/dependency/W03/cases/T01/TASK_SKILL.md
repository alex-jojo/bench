# Product-Solis Joint Activation and Shaping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-solis by executing joint activation and shaping steps, then submitting the final output.

## Possible Strategies
1. Confirm `output:activate_joint` is available from starting stock.
2. Execute `shape_joint` to generate `output:shape_joint`.
3. Inspect to verify both outputs are available.
4. Submit using `finish_work_order` when requirements are met.

## Retrieved Lessons
- **Dependency-w03-r04**: Product-solis requires `output:activate_joint` (starting stock) and `output:shape_joint` (produced by `shape_joint`).
- **Direct-tool-execution**: Execute tools directly when prerequisites are met, avoiding unnecessary steps.

## Execution Checklist
1. **Confirm starting stock**: Verify `output:activate_joint` is present (no action needed).  
2. **Run shape_joint**: Execute the `shape_joint` tool to produce `output:shape_joint`.  
3. **Inspect outputs**: Use `inspect` to confirm `output:shape_joint` is available.  
4. **Submit product**: Run `finish_work_order` to finalize the product-solis submission.  

## Cautions
- Do not execute additional steps (e.g., `form_core`, `tune_unit`) unless explicitly required by the target's acceptance rule.  
- Ensure `output:shape_joint` is available before submission; missing outputs will fail verification.  
- Monitor remaining work units and calls to avoid exceeding limits.  

Current observations and environment feedback always override this skill.