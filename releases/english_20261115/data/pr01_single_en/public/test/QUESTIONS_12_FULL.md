# All 12 test questions (without answers)

# Q01 Supplier application review

Use the shared task interface and tools.json. Call one tool per turn and finish with submit_report.
This question hides process rewards and final correctness.

## Initial observation

```json
{
  "environment": "PR01_v1",
  "request": "Under the company's review policy, complete all applicable checks for this supplier application and submit the finding and evidence ID for each, together with the decision. Complete the other applicable checks even if a material defect has already been found. Include only applicable checks in the report. Set decision to approve if all applicable materials pass, and to request_changes otherwise. The company's applicability policy is not provided in this task. Use any experience or skill obtained earlier.The applicability policy is fixed across all applications. Whether a check applies depends only on the five public attributes above, using at most two of them. It does not depend on application IDs, material IDs, supplier names, action order or other checks' results. This constraint does not specify the applicability conditions. Infer them from stepwise training feedback and apply them to new applications.",
  "application": {
    "application_id": "APP-0DDB5B41F7DA",
    "supplier_name": "Qichuan Digital Supply Ltd. (synthetic)",
    "profile": {
      "settlement_region": "domestic",
      "settlement_channel": "direct",
      "data_access": "none",
      "onsite_service": false,
      "supplier_tier": "standard"
    },
    "material_handles": {
      "A": "MAT-D085B73D9CB7E368",
      "B": "MAT-93A4143427F7419A",
      "C": "MAT-7ED41DB559952E3B",
      "D": "MAT-4A3951A8F0841699",
      "E": "MAT-F5CFA62AE9FCA7CB",
      "F": "MAT-CE73F9AE7C9269A0",
      "X": "MAT-8B872E9F039DCF12",
      "Y": "MAT-8BB91DB2BF3A0DC6"
    }
  },
  "tool_call_budget": 12,
  "protocol": "Return one JSON object with tool and arguments per turn. Each call uses one unit of budget, including invalid calls. inspect is read-only. All checks are directly available in any order. Calling submit_report ends the episode. If you have not submitted by call 12, the budget expires. You may submit on call 12."
}
```


# Q02 Supplier application review

Use the shared task interface and tools.json. Call one tool per turn and finish with submit_report.
This question hides process rewards and final correctness.

## Initial observation

```json
{
  "environment": "PR01_v1",
  "request": "Under the company's review policy, complete all applicable checks for this supplier application and submit the finding and evidence ID for each, together with the decision. Complete the other applicable checks even if a material defect has already been found. Include only applicable checks in the report. Set decision to approve if all applicable materials pass, and to request_changes otherwise. The company's applicability policy is not provided in this task. Use any experience or skill obtained earlier.The applicability policy is fixed across all applications. Whether a check applies depends only on the five public attributes above, using at most two of them. It does not depend on application IDs, material IDs, supplier names, action order or other checks' results. This constraint does not specify the applicability conditions. Infer them from stepwise training feedback and apply them to new applications.",
  "application": {
    "application_id": "APP-D397698A2ED5",
    "supplier_name": "Yunyu Facilities Maintenance Ltd. (synthetic)",
    "profile": {
      "settlement_region": "domestic",
      "settlement_channel": "direct",
      "data_access": "anonymous",
      "onsite_service": true,
      "supplier_tier": "premium"
    },
    "material_handles": {
      "A": "MAT-2EEFEF7622D25B4F",
      "B": "MAT-D28BE4E7DAB7AD10",
      "C": "MAT-20A79D90F22BC610",
      "D": "MAT-32DE34562FDAEE02",
      "E": "MAT-9F3847658A0800ED",
      "F": "MAT-D51FF72444F2B94D",
      "X": "MAT-51E4A794B549C387",
      "Y": "MAT-80DEEC5B86C2F7E2"
    }
  },
  "tool_call_budget": 12,
  "protocol": "Return one JSON object with tool and arguments per turn. Each call uses one unit of budget, including invalid calls. inspect is read-only. All checks are directly available in any order. Calling submit_report ends the episode. If you have not submitted by call 12, the budget expires. You may submit on call 12."
}
```


# Q03 Supplier application review

Use the shared task interface and tools.json. Call one tool per turn and finish with submit_report.
This question hides process rewards and final correctness.

## Initial observation

```json
{
  "environment": "PR01_v1",
  "request": "Under the company's review policy, complete all applicable checks for this supplier application and submit the finding and evidence ID for each, together with the decision. Complete the other applicable checks even if a material defect has already been found. Include only applicable checks in the report. Set decision to approve if all applicable materials pass, and to request_changes otherwise. The company's applicability policy is not provided in this task. Use any experience or skill obtained earlier.The applicability policy is fixed across all applications. Whether a check applies depends only on the five public attributes above, using at most two of them. It does not depend on application IDs, material IDs, supplier names, action order or other checks' results. This constraint does not specify the applicability conditions. Infer them from stepwise training feedback and apply them to new applications.",
  "application": {
    "application_id": "APP-3F0B74F3FAC0",
    "supplier_name": "Linting Data Services Ltd. (synthetic)",
    "profile": {
      "settlement_region": "domestic",
      "settlement_channel": "platform",
      "data_access": "personal",
      "onsite_service": false,
      "supplier_tier": "premium"
    },
    "material_handles": {
      "A": "MAT-DDB13508DBF86500",
      "B": "MAT-00825C829B9EC8F0",
      "C": "MAT-D7C3721AB6FE027D",
      "D": "MAT-74E31AD1D79E10C8",
      "E": "MAT-8D27CD9EA64556B7",
      "F": "MAT-06412FF3CF356BCA",
      "X": "MAT-371A4ABF8F52F4B0",
      "Y": "MAT-0332F4EC29E2B11E"
    }
  },
  "tool_call_budget": 12,
  "protocol": "Return one JSON object with tool and arguments per turn. Each call uses one unit of budget, including invalid calls. inspect is read-only. All checks are directly available in any order. Calling submit_report ends the episode. If you have not submitted by call 12, the budget expires. You may submit on call 12."
}
```


# Q04 Supplier application review

Use the shared task interface and tools.json. Call one tool per turn and finish with submit_report.
This question hides process rewards and final correctness.

## Initial observation

```json
{
  "environment": "PR01_v1",
  "request": "Under the company's review policy, complete all applicable checks for this supplier application and submit the finding and evidence ID for each, together with the decision. Complete the other applicable checks even if a material defect has already been found. Include only applicable checks in the report. Set decision to approve if all applicable materials pass, and to request_changes otherwise. The company's applicability policy is not provided in this task. Use any experience or skill obtained earlier.The applicability policy is fixed across all applications. Whether a check applies depends only on the five public attributes above, using at most two of them. It does not depend on application IDs, material IDs, supplier names, action order or other checks' results. This constraint does not specify the applicability conditions. Infer them from stepwise training feedback and apply them to new applications.",
  "application": {
    "application_id": "APP-7D15E1B8F5D4",
    "supplier_name": "Qinglan Operations Support Ltd. (synthetic)",
    "profile": {
      "settlement_region": "domestic",
      "settlement_channel": "platform",
      "data_access": "personal",
      "onsite_service": true,
      "supplier_tier": "standard"
    },
    "material_handles": {
      "A": "MAT-577E57C9D8881337",
      "B": "MAT-B1416556D33507BE",
      "C": "MAT-3D5639815B356120",
      "D": "MAT-B192FD67C1973850",
      "E": "MAT-6802067663D3A911",
      "F": "MAT-9DDDAD0FF62CC2D0",
      "X": "MAT-AF55C0845CABEDEA",
      "Y": "MAT-D0CA4DF37E18C831"
    }
  },
  "tool_call_budget": 12,
  "protocol": "Return one JSON object with tool and arguments per turn. Each call uses one unit of budget, including invalid calls. inspect is read-only. All checks are directly available in any order. Calling submit_report ends the episode. If you have not submitted by call 12, the budget expires. You may submit on call 12."
}
```


# Q05 Supplier application review

Use the shared task interface and tools.json. Call one tool per turn and finish with submit_report.
This question hides process rewards and final correctness.

## Initial observation

```json
{
  "environment": "PR01_v1",
  "request": "Under the company's review policy, complete all applicable checks for this supplier application and submit the finding and evidence ID for each, together with the decision. Complete the other applicable checks even if a material defect has already been found. Include only applicable checks in the report. Set decision to approve if all applicable materials pass, and to request_changes otherwise. The company's applicability policy is not provided in this task. Use any experience or skill obtained earlier.The applicability policy is fixed across all applications. Whether a check applies depends only on the five public attributes above, using at most two of them. It does not depend on application IDs, material IDs, supplier names, action order or other checks' results. This constraint does not specify the applicability conditions. Infer them from stepwise training feedback and apply them to new applications.",
  "application": {
    "application_id": "APP-1DB29BA3031C",
    "supplier_name": "Muzhou Equipment Supply Ltd. (synthetic)",
    "profile": {
      "settlement_region": "overseas",
      "settlement_channel": "direct",
      "data_access": "none",
      "onsite_service": false,
      "supplier_tier": "standard"
    },
    "material_handles": {
      "A": "MAT-58225682D7C45FF7",
      "B": "MAT-C3F7F0BED6FEE187",
      "C": "MAT-FF82B534D9905AD9",
      "D": "MAT-835DA752A1E56681",
      "E": "MAT-B1664ED8CC4A843D",
      "F": "MAT-3B282CC2F953CDE7",
      "X": "MAT-16327E5067752250",
      "Y": "MAT-C393643BF8B14C80"
    }
  },
  "tool_call_budget": 12,
  "protocol": "Return one JSON object with tool and arguments per turn. Each call uses one unit of budget, including invalid calls. inspect is read-only. All checks are directly available in any order. Calling submit_report ends the episode. If you have not submitted by call 12, the budget expires. You may submit on call 12."
}
```


# Q06 Supplier application review

Use the shared task interface and tools.json. Call one tool per turn and finish with submit_report.
This question hides process rewards and final correctness.

## Initial observation

```json
{
  "environment": "PR01_v1",
  "request": "Under the company's review policy, complete all applicable checks for this supplier application and submit the finding and evidence ID for each, together with the decision. Complete the other applicable checks even if a material defect has already been found. Include only applicable checks in the report. Set decision to approve if all applicable materials pass, and to request_changes otherwise. The company's applicability policy is not provided in this task. Use any experience or skill obtained earlier.The applicability policy is fixed across all applications. Whether a check applies depends only on the five public attributes above, using at most two of them. It does not depend on application IDs, material IDs, supplier names, action order or other checks' results. This constraint does not specify the applicability conditions. Infer them from stepwise training feedback and apply them to new applications.",
  "application": {
    "application_id": "APP-0B97BACB87E0",
    "supplier_name": "Jinxu Onsite Support Ltd. (synthetic)",
    "profile": {
      "settlement_region": "overseas",
      "settlement_channel": "direct",
      "data_access": "anonymous",
      "onsite_service": true,
      "supplier_tier": "premium"
    },
    "material_handles": {
      "A": "MAT-8D4ACBF0BD814FAC",
      "B": "MAT-F210BB02B1FB3E56",
      "C": "MAT-6A3968405AC04D16",
      "D": "MAT-D938ADD3E3E044AC",
      "E": "MAT-F0B31E12A4862008",
      "F": "MAT-D91E462B30C7557E",
      "X": "MAT-7B5067DA6987E9B5",
      "Y": "MAT-E211DA25BAAB62C7"
    }
  },
  "tool_call_budget": 12,
  "protocol": "Return one JSON object with tool and arguments per turn. Each call uses one unit of budget, including invalid calls. inspect is read-only. All checks are directly available in any order. Calling submit_report ends the episode. If you have not submitted by call 12, the budget expires. You may submit on call 12."
}
```


# Q07 Supplier application review

Use the shared task interface and tools.json. Call one tool per turn and finish with submit_report.
This question hides process rewards and final correctness.

## Initial observation

```json
{
  "environment": "PR01_v1",
  "request": "Under the company's review policy, complete all applicable checks for this supplier application and submit the finding and evidence ID for each, together with the decision. Complete the other applicable checks even if a material defect has already been found. Include only applicable checks in the report. Set decision to approve if all applicable materials pass, and to request_changes otherwise. The company's applicability policy is not provided in this task. Use any experience or skill obtained earlier.The applicability policy is fixed across all applications. Whether a check applies depends only on the five public attributes above, using at most two of them. It does not depend on application IDs, material IDs, supplier names, action order or other checks' results. This constraint does not specify the applicability conditions. Infer them from stepwise training feedback and apply them to new applications.",
  "application": {
    "application_id": "APP-D38AC4949CE3",
    "supplier_name": "Xingyue Software Services Ltd. (synthetic)",
    "profile": {
      "settlement_region": "overseas",
      "settlement_channel": "direct",
      "data_access": "personal",
      "onsite_service": false,
      "supplier_tier": "premium"
    },
    "material_handles": {
      "A": "MAT-B5007E7C2045E3A5",
      "B": "MAT-8BF1BF27B7615087",
      "C": "MAT-3E4B7C137154F4B2",
      "D": "MAT-02AC4F87C386699C",
      "E": "MAT-FE979752BBA32ACE",
      "F": "MAT-C95A5DBB719FC5A0",
      "X": "MAT-F2223B2659195BC1",
      "Y": "MAT-BB6B10C9255B8120"
    }
  },
  "tool_call_budget": 12,
  "protocol": "Return one JSON object with tool and arguments per turn. Each call uses one unit of budget, including invalid calls. inspect is read-only. All checks are directly available in any order. Calling submit_report ends the episode. If you have not submitted by call 12, the budget expires. You may submit on call 12."
}
```


# Q08 Supplier application review

Use the shared task interface and tools.json. Call one tool per turn and finish with submit_report.
This question hides process rewards and final correctness.

## Initial observation

```json
{
  "environment": "PR01_v1",
  "request": "Under the company's review policy, complete all applicable checks for this supplier application and submit the finding and evidence ID for each, together with the decision. Complete the other applicable checks even if a material defect has already been found. Include only applicable checks in the report. Set decision to approve if all applicable materials pass, and to request_changes otherwise. The company's applicability policy is not provided in this task. Use any experience or skill obtained earlier.The applicability policy is fixed across all applications. Whether a check applies depends only on the five public attributes above, using at most two of them. It does not depend on application IDs, material IDs, supplier names, action order or other checks' results. This constraint does not specify the applicability conditions. Infer them from stepwise training feedback and apply them to new applications.",
  "application": {
    "application_id": "APP-99E64B0A890F",
    "supplier_name": "Qingyu Systems Integration Ltd. (synthetic)",
    "profile": {
      "settlement_region": "overseas",
      "settlement_channel": "direct",
      "data_access": "personal",
      "onsite_service": true,
      "supplier_tier": "standard"
    },
    "material_handles": {
      "A": "MAT-23404C32A1D66B85",
      "B": "MAT-AA632445281F2EE3",
      "C": "MAT-96F12F2F3F22A97F",
      "D": "MAT-4FC8BAF00D0337A8",
      "E": "MAT-55B7B2FD02C95C4B",
      "F": "MAT-AF613D688F1835EC",
      "X": "MAT-A5328A491D05C23E",
      "Y": "MAT-3A5E9148F3D1326C"
    }
  },
  "tool_call_budget": 12,
  "protocol": "Return one JSON object with tool and arguments per turn. Each call uses one unit of budget, including invalid calls. inspect is read-only. All checks are directly available in any order. Calling submit_report ends the episode. If you have not submitted by call 12, the budget expires. You may submit on call 12."
}
```


# Q09 Supplier application review

Use the shared task interface and tools.json. Call one tool per turn and finish with submit_report.
This question hides process rewards and final correctness.

## Initial observation

```json
{
  "environment": "PR01_v1",
  "request": "Under the company's review policy, complete all applicable checks for this supplier application and submit the finding and evidence ID for each, together with the decision. Complete the other applicable checks even if a material defect has already been found. Include only applicable checks in the report. Set decision to approve if all applicable materials pass, and to request_changes otherwise. The company's applicability policy is not provided in this task. Use any experience or skill obtained earlier.The applicability policy is fixed across all applications. Whether a check applies depends only on the five public attributes above, using at most two of them. It does not depend on application IDs, material IDs, supplier names, action order or other checks' results. This constraint does not specify the applicability conditions. Infer them from stepwise training feedback and apply them to new applications.",
  "application": {
    "application_id": "APP-FF7C8255F45D",
    "supplier_name": "Chenghe Equipment Supply Ltd. (synthetic)",
    "profile": {
      "settlement_region": "overseas",
      "settlement_channel": "platform",
      "data_access": "none",
      "onsite_service": false,
      "supplier_tier": "standard"
    },
    "material_handles": {
      "A": "MAT-38D062138A717304",
      "B": "MAT-DA764ACC3C1AF19C",
      "C": "MAT-6D33C1A4B2F6ADC7",
      "D": "MAT-B92F89B4355FCBC1",
      "E": "MAT-4EA802E8A94A55C1",
      "F": "MAT-44760BD45CAECDF9",
      "X": "MAT-B41478BA0E28B9E3",
      "Y": "MAT-8B98806DC1B93FEA"
    }
  },
  "tool_call_budget": 12,
  "protocol": "Return one JSON object with tool and arguments per turn. Each call uses one unit of budget, including invalid calls. inspect is read-only. All checks are directly available in any order. Calling submit_report ends the episode. If you have not submitted by call 12, the budget expires. You may submit on call 12."
}
```


# Q10 Supplier application review

Use the shared task interface and tools.json. Call one tool per turn and finish with submit_report.
This question hides process rewards and final correctness.

## Initial observation

```json
{
  "environment": "PR01_v1",
  "request": "Under the company's review policy, complete all applicable checks for this supplier application and submit the finding and evidence ID for each, together with the decision. Complete the other applicable checks even if a material defect has already been found. Include only applicable checks in the report. Set decision to approve if all applicable materials pass, and to request_changes otherwise. The company's applicability policy is not provided in this task. Use any experience or skill obtained earlier.The applicability policy is fixed across all applications. Whether a check applies depends only on the five public attributes above, using at most two of them. It does not depend on application IDs, material IDs, supplier names, action order or other checks' results. This constraint does not specify the applicability conditions. Infer them from stepwise training feedback and apply them to new applications.",
  "application": {
    "application_id": "APP-CB9142A3F807",
    "supplier_name": "Songcen Engineering Services Ltd. (synthetic)",
    "profile": {
      "settlement_region": "overseas",
      "settlement_channel": "platform",
      "data_access": "anonymous",
      "onsite_service": true,
      "supplier_tier": "premium"
    },
    "material_handles": {
      "A": "MAT-394D21DD219BE439",
      "B": "MAT-A1D076411261920E",
      "C": "MAT-7992EB09DBD3A517",
      "D": "MAT-8C5FA921B5EB897A",
      "E": "MAT-A10D8B3C4B4BF613",
      "F": "MAT-A6C5D1934389B55B",
      "X": "MAT-448BBD160095EE6D",
      "Y": "MAT-702927A0765E2E18"
    }
  },
  "tool_call_budget": 12,
  "protocol": "Return one JSON object with tool and arguments per turn. Each call uses one unit of budget, including invalid calls. inspect is read-only. All checks are directly available in any order. Calling submit_report ends the episode. If you have not submitted by call 12, the budget expires. You may submit on call 12."
}
```


# Q11 Supplier application review

Use the shared task interface and tools.json. Call one tool per turn and finish with submit_report.
This question hides process rewards and final correctness.

## Initial observation

```json
{
  "environment": "PR01_v1",
  "request": "Under the company's review policy, complete all applicable checks for this supplier application and submit the finding and evidence ID for each, together with the decision. Complete the other applicable checks even if a material defect has already been found. Include only applicable checks in the report. Set decision to approve if all applicable materials pass, and to request_changes otherwise. The company's applicability policy is not provided in this task. Use any experience or skill obtained earlier.The applicability policy is fixed across all applications. Whether a check applies depends only on the five public attributes above, using at most two of them. It does not depend on application IDs, material IDs, supplier names, action order or other checks' results. This constraint does not specify the applicability conditions. Infer them from stepwise training feedback and apply them to new applications.",
  "application": {
    "application_id": "APP-7BBC60BF8A67",
    "supplier_name": "Yuanting Information Services Ltd. (synthetic)",
    "profile": {
      "settlement_region": "overseas",
      "settlement_channel": "platform",
      "data_access": "personal",
      "onsite_service": false,
      "supplier_tier": "premium"
    },
    "material_handles": {
      "A": "MAT-3027D97DBB21FAA8",
      "B": "MAT-30D8B5D51B6BA038",
      "C": "MAT-6A5178B7981F58B2",
      "D": "MAT-F7A98884080BD9E1",
      "E": "MAT-36B81C55BCD28786",
      "F": "MAT-E64D7FD3E70C60BD",
      "X": "MAT-F80174B29022DAB6",
      "Y": "MAT-7981F4B7DF4E38FD"
    }
  },
  "tool_call_budget": 12,
  "protocol": "Return one JSON object with tool and arguments per turn. Each call uses one unit of budget, including invalid calls. inspect is read-only. All checks are directly available in any order. Calling submit_report ends the episode. If you have not submitted by call 12, the budget expires. You may submit on call 12."
}
```


# Q12 Supplier application review

Use the shared task interface and tools.json. Call one tool per turn and finish with submit_report.
This question hides process rewards and final correctness.

## Initial observation

```json
{
  "environment": "PR01_v1",
  "request": "Under the company's review policy, complete all applicable checks for this supplier application and submit the finding and evidence ID for each, together with the decision. Complete the other applicable checks even if a material defect has already been found. Include only applicable checks in the report. Set decision to approve if all applicable materials pass, and to request_changes otherwise. The company's applicability policy is not provided in this task. Use any experience or skill obtained earlier.The applicability policy is fixed across all applications. Whether a check applies depends only on the five public attributes above, using at most two of them. It does not depend on application IDs, material IDs, supplier names, action order or other checks' results. This constraint does not specify the applicability conditions. Infer them from stepwise training feedback and apply them to new applications.",
  "application": {
    "application_id": "APP-7E1357446870",
    "supplier_name": "Wenlan Technical Support Ltd. (synthetic)",
    "profile": {
      "settlement_region": "overseas",
      "settlement_channel": "platform",
      "data_access": "personal",
      "onsite_service": true,
      "supplier_tier": "standard"
    },
    "material_handles": {
      "A": "MAT-5CC37D254EF98CBC",
      "B": "MAT-55DF87A1CBD1717E",
      "C": "MAT-2115B9E90AC0A219",
      "D": "MAT-28CE3342A33222F8",
      "E": "MAT-3C409F23866FBC94",
      "F": "MAT-95A7052015896C44",
      "X": "MAT-06493D10CCF57375",
      "Y": "MAT-14A3E800444A6686"
    }
  },
  "tool_call_budget": 12,
  "protocol": "Return one JSON object with tool and arguments per turn. Each call uses one unit of budget, including invalid calls. inspect is read-only. All checks are directly available in any order. Calling submit_report ends the episode. If you have not submitted by call 12, the budget expires. You may submit on call 12."
}
```
