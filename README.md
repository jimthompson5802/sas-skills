# SAS Skills

This repository provides an agent skill for turning a SAS program or pipeline into a standalone Markdown functional specification for reimplementation in another language.

## Use the skill

Open this repository in an agent that discovers skills in `.agents/skills`. To use the skill in another project, copy the entire [`sas-functional-spec`](.agents/skills/sas-functional-spec) directory into that project's `.agents/skills/` directory. If your agent does not discover skills automatically, point it to [`SKILL.md`](.agents/skills/sas-functional-spec/SKILL.md).

Give the agent the SAS entry point and, when relevant, the release or configuration to document. Provide any included source, macros, lookup data, dataset metadata, and expected outputs you have. For example:

> Use `sas-functional-spec` to document `sas/monthly-report.sas` for reimplementation in Python. Write the specification to `docs/monthly-report.md`.

The specification covers input and output contracts, dataset schemas, business rules and calculations, and edge cases that affect results. It flags unresolved behavior that matters to the reimplementation. If you omit the output path, the skill uses the project's established specification location or defaults to `docs/functional-specs/<program-stem>.md`.

## Extract a SAS dataset schema

The bundled Python helper reads column metadata from a `.sas7bdat` file without loading data rows. Run these commands from the repository root and replace the dataset path with your own:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r .agents/skills/sas-functional-spec/requirements.txt
.venv/bin/python .agents/skills/sas-functional-spec/scripts/extract_schema.py /path/to/dataset.sas7bdat
```

The helper writes JSON to standard output with column names in stored order, SAS types, storage lengths in bytes, formats, and labels where available. PROC CONTENTS listings and the active SAS source can supply attributes the helper does not report, such as informats.
