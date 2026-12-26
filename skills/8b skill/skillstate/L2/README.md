# Qwen3-8B SkillState L2 skills

Qwen3-8B produced 192 frozen skills across 16 environments. Each `SKILL.md` preserves the exact model output, including whitespace. These counts measure generation coverage.

| Family | Frozen skills | L2 groups | L1 sets from snapshot | Later L1 sets | New L1 sets from rerun |
| --- | ---: | ---: | ---: | ---: | ---: |
| Boolean | 48 | 48 | 36 | 12 | 0 |
| Dependency | 48 | 462 | 33 | 2 | 13 |
| Multi-select | 48 | 360 | 48 | 0 | 0 |
| State prediction | 48 | 216 | 46 | 0 | 2 |
| **Total** | **192** | **1,086** | **163** | **14** | **15** |

## Browse by instance

Each link opens the frozen skill for one instance. Ledger and rail junction both use the R prefix. Their family directories distinguish them.

### Boolean

| Environment | Instances |
| --- | --- |
| Code review | [CO01](boolean/CO01/SKILL.md) · [CO02](boolean/CO02/SKILL.md) · [CO03](boolean/CO03/SKILL.md) · [CO04](boolean/CO04/SKILL.md) · [CO05](boolean/CO05/SKILL.md) · [CO06](boolean/CO06/SKILL.md) · [CO07](boolean/CO07/SKILL.md) · [CO08](boolean/CO08/SKILL.md) · [CO09](boolean/CO09/SKILL.md) · [CO10](boolean/CO10/SKILL.md) · [CO11](boolean/CO11/SKILL.md) · [CO12](boolean/CO12/SKILL.md) |
| Hotel | [HT01](boolean/HT01/SKILL.md) · [HT02](boolean/HT02/SKILL.md) · [HT03](boolean/HT03/SKILL.md) · [HT04](boolean/HT04/SKILL.md) · [HT05](boolean/HT05/SKILL.md) · [HT06](boolean/HT06/SKILL.md) · [HT07](boolean/HT07/SKILL.md) · [HT08](boolean/HT08/SKILL.md) · [HT09](boolean/HT09/SKILL.md) · [HT10](boolean/HT10/SKILL.md) · [HT11](boolean/HT11/SKILL.md) · [HT12](boolean/HT12/SKILL.md) |
| Email priority | [MX01](boolean/MX01/SKILL.md) · [MX02](boolean/MX02/SKILL.md) · [MX03](boolean/MX03/SKILL.md) · [MX04](boolean/MX04/SKILL.md) · [MX05](boolean/MX05/SKILL.md) · [MX06](boolean/MX06/SKILL.md) · [MX07](boolean/MX07/SKILL.md) · [MX08](boolean/MX08/SKILL.md) · [MX09](boolean/MX09/SKILL.md) · [MX10](boolean/MX10/SKILL.md) · [MX11](boolean/MX11/SKILL.md) · [MX12](boolean/MX12/SKILL.md) |
| Order promotion | [OD01](boolean/OD01/SKILL.md) · [OD02](boolean/OD02/SKILL.md) · [OD03](boolean/OD03/SKILL.md) · [OD04](boolean/OD04/SKILL.md) · [OD05](boolean/OD05/SKILL.md) · [OD06](boolean/OD06/SKILL.md) · [OD07](boolean/OD07/SKILL.md) · [OD08](boolean/OD08/SKILL.md) · [OD09](boolean/OD09/SKILL.md) · [OD10](boolean/OD10/SKILL.md) · [OD11](boolean/OD11/SKILL.md) · [OD12](boolean/OD12/SKILL.md) |

### Dependency

| Environment | Instances |
| --- | --- |
| Component upgrade | [CU01](dependency/CU01/SKILL.md) · [CU02](dependency/CU02/SKILL.md) · [CU03](dependency/CU03/SKILL.md) · [CU04](dependency/CU04/SKILL.md) · [CU05](dependency/CU05/SKILL.md) · [CU06](dependency/CU06/SKILL.md) · [CU07](dependency/CU07/SKILL.md) · [CU08](dependency/CU08/SKILL.md) · [CU09](dependency/CU09/SKILL.md) · [CU10](dependency/CU10/SKILL.md) · [CU11](dependency/CU11/SKILL.md) · [CU12](dependency/CU12/SKILL.md) |
| Floor plan | [FP01](dependency/FP01/SKILL.md) · [FP02](dependency/FP02/SKILL.md) · [FP03](dependency/FP03/SKILL.md) · [FP04](dependency/FP04/SKILL.md) · [FP05](dependency/FP05/SKILL.md) · [FP06](dependency/FP06/SKILL.md) · [FP07](dependency/FP07/SKILL.md) · [FP08](dependency/FP08/SKILL.md) · [FP09](dependency/FP09/SKILL.md) · [FP10](dependency/FP10/SKILL.md) · [FP11](dependency/FP11/SKILL.md) · [FP12](dependency/FP12/SKILL.md) |
| Ledger | [R01](dependency/R01/SKILL.md) · [R02](dependency/R02/SKILL.md) · [R03](dependency/R03/SKILL.md) · [R04](dependency/R04/SKILL.md) · [R05](dependency/R05/SKILL.md) · [R06](dependency/R06/SKILL.md) · [R07](dependency/R07/SKILL.md) · [R08](dependency/R08/SKILL.md) · [R09](dependency/R09/SKILL.md) · [R10](dependency/R10/SKILL.md) · [R11](dependency/R11/SKILL.md) · [R12](dependency/R12/SKILL.md) |
| Workshop | [W01](dependency/W01/SKILL.md) · [W02](dependency/W02/SKILL.md) · [W03](dependency/W03/SKILL.md) · [W04](dependency/W04/SKILL.md) · [W05](dependency/W05/SKILL.md) · [W06](dependency/W06/SKILL.md) · [W07](dependency/W07/SKILL.md) · [W08](dependency/W08/SKILL.md) · [W09](dependency/W09/SKILL.md) · [W10](dependency/W10/SKILL.md) · [W11](dependency/W11/SKILL.md) · [W12](dependency/W12/SKILL.md) |

### Multi-select

| Environment | Instances |
| --- | --- |
| Gift box | [GB01](multi_select/GB01/SKILL.md) · [GB02](multi_select/GB02/SKILL.md) · [GB03](multi_select/GB03/SKILL.md) · [GB04](multi_select/GB04/SKILL.md) · [GB05](multi_select/GB05/SKILL.md) · [GB06](multi_select/GB06/SKILL.md) · [GB07](multi_select/GB07/SKILL.md) · [GB08](multi_select/GB08/SKILL.md) · [GB09](multi_select/GB09/SKILL.md) · [GB10](multi_select/GB10/SKILL.md) · [GB11](multi_select/GB11/SKILL.md) · [GB12](multi_select/GB12/SKILL.md) |
| Meeting room | [MR01](multi_select/MR01/SKILL.md) · [MR02](multi_select/MR02/SKILL.md) · [MR03](multi_select/MR03/SKILL.md) · [MR04](multi_select/MR04/SKILL.md) · [MR05](multi_select/MR05/SKILL.md) · [MR06](multi_select/MR06/SKILL.md) · [MR07](multi_select/MR07/SKILL.md) · [MR08](multi_select/MR08/SKILL.md) · [MR09](multi_select/MR09/SKILL.md) · [MR10](multi_select/MR10/SKILL.md) · [MR11](multi_select/MR11/SKILL.md) · [MR12](multi_select/MR12/SKILL.md) |
| Onboarding letter | [OL01](multi_select/OL01/SKILL.md) · [OL02](multi_select/OL02/SKILL.md) · [OL03](multi_select/OL03/SKILL.md) · [OL04](multi_select/OL04/SKILL.md) · [OL05](multi_select/OL05/SKILL.md) · [OL06](multi_select/OL06/SKILL.md) · [OL07](multi_select/OL07/SKILL.md) · [OL08](multi_select/OL08/SKILL.md) · [OL09](multi_select/OL09/SKILL.md) · [OL10](multi_select/OL10/SKILL.md) · [OL11](multi_select/OL11/SKILL.md) · [OL12](multi_select/OL12/SKILL.md) |
| Supplier review | [PR01](multi_select/PR01/SKILL.md) · [PR02](multi_select/PR02/SKILL.md) · [PR03](multi_select/PR03/SKILL.md) · [PR04](multi_select/PR04/SKILL.md) · [PR05](multi_select/PR05/SKILL.md) · [PR06](multi_select/PR06/SKILL.md) · [PR07](multi_select/PR07/SKILL.md) · [PR08](multi_select/PR08/SKILL.md) · [PR09](multi_select/PR09/SKILL.md) · [PR10](multi_select/PR10/SKILL.md) · [PR11](multi_select/PR11/SKILL.md) · [PR12](multi_select/PR12/SKILL.md) |

### State prediction

| Environment | Instances |
| --- | --- |
| Board | [P01](state_prediction/P01/SKILL.md) · [P02](state_prediction/P02/SKILL.md) · [P03](state_prediction/P03/SKILL.md) · [P04](state_prediction/P04/SKILL.md) · [P05](state_prediction/P05/SKILL.md) · [P06](state_prediction/P06/SKILL.md) · [P07](state_prediction/P07/SKILL.md) · [P08](state_prediction/P08/SKILL.md) · [P09](state_prediction/P09/SKILL.md) · [P10](state_prediction/P10/SKILL.md) · [P11](state_prediction/P11/SKILL.md) · [P12](state_prediction/P12/SKILL.md) |
| Queue editor | [Q01](state_prediction/Q01/SKILL.md) · [Q02](state_prediction/Q02/SKILL.md) · [Q03](state_prediction/Q03/SKILL.md) · [Q04](state_prediction/Q04/SKILL.md) · [Q05](state_prediction/Q05/SKILL.md) · [Q06](state_prediction/Q06/SKILL.md) · [Q07](state_prediction/Q07/SKILL.md) · [Q08](state_prediction/Q08/SKILL.md) · [Q09](state_prediction/Q09/SKILL.md) · [Q10](state_prediction/Q10/SKILL.md) · [Q11](state_prediction/Q11/SKILL.md) · [Q12](state_prediction/Q12/SKILL.md) |
| Rail junction | [R01](state_prediction/R01/SKILL.md) · [R02](state_prediction/R02/SKILL.md) · [R03](state_prediction/R03/SKILL.md) · [R04](state_prediction/R04/SKILL.md) · [R05](state_prediction/R05/SKILL.md) · [R06](state_prediction/R06/SKILL.md) · [R07](state_prediction/R07/SKILL.md) · [R08](state_prediction/R08/SKILL.md) · [R09](state_prediction/R09/SKILL.md) · [R10](state_prediction/R10/SKILL.md) · [R11](state_prediction/R11/SKILL.md) · [R12](state_prediction/R12/SKILL.md) |
| Tank | [TK01](state_prediction/TK01/SKILL.md) · [TK02](state_prediction/TK02/SKILL.md) · [TK03](state_prediction/TK03/SKILL.md) · [TK04](state_prediction/TK04/SKILL.md) · [TK05](state_prediction/TK05/SKILL.md) · [TK06](state_prediction/TK06/SKILL.md) · [TK07](state_prediction/TK07/SKILL.md) · [TK08](state_prediction/TK08/SKILL.md) · [TK09](state_prediction/TK09/SKILL.md) · [TK10](state_prediction/TK10/SKILL.md) · [TK11](state_prediction/TK11/SKILL.md) · [TK12](state_prediction/TK12/SKILL.md) |

## Inputs and generation

On December 17, 2026, the writer at revision `e592fb9b` used 175 [selected L1 sets](../L1-verified/) from `d23a531c` and 14 sets that finished Predict Cross verification later. On December 19, revision `a0a3b7bc` generated fresh L1 drafts, checked them with Predict Cross and synthesized L2 for [component upgrade CU07](dependency/CU07/SKILL.md), [board P01](state_prediction/P01/SKILL.md) and [rail junction R01](state_prediction/R01/SKILL.md). On December 25–26, revision `8803b996` regenerated L1 and L2 for FP01–FP12 with process feedback. Each run used 20 public training histories per instance. The [L1 collection](../coverage.json) includes all 192 selections.

The [system prompt](SYSTEM.txt) asks the writer to check for conflicting L1 claims and resolve them using observed training triples. The [prompt code](../../../../algorithm/skillstate/llm_replay/l2_prompts.py) supplies the environment reference separately. All runs used the same system prompt at temperature 0.6 with replay disabled.

The [coverage record](coverage.json) lists each skill, its group count, the source run and the SHA-256 digests of the selected L1 `skills.json` and frozen L2 text. The top-level run ID and writer revision describe the December 17 run. The three December 19 entries and the 12 updated Floor Plan entries specify their own run ID and writer revision. To verify the files, run `sha256sum -c SHA256SUMS` from the [SkillState directory](../).
