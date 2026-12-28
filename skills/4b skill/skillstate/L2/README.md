# Qwen3-4B SkillState L2

The [manifest](coverage.json) lists 192 frozen policies, each trained on 20 histories. The original batch supplies 168 policies. The later batch supplies 24, including all twelve Floor Plan instances. Each file at `<family>/<instance>/SKILL.md` preserves the frozen library bytes.

| Family | Instances | L2 groups |
| --- | ---: | ---: |
| boolean | 48 | 48 |
| dependency | 48 | 462 |
| multi_select | 48 | 360 |
| state_prediction | 48 | 216 |
| Total | 192 | 1086 |
