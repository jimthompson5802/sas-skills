---
name: sas-functional-spec
description: Reverse-engineer a SAS program or pipeline into a Markdown functional specification for reimplementation in another language. Use when asked to extract business rules, calculations, dataset schemas, and input/output contracts from SAS source.
---

# SAS functional specification

Produce a standalone Markdown specification that a developer can implement without reading the SAS source. Describe observable behavior in language-neutral terms. Include SAS-specific terminology only when it is essential to express a requirement, and explain the effect a replacement must reproduce.

## Trace behavior

1. Identify the requested program and the release or configuration in scope. Read the active source and follow includes, invoked macros, parameters, lookup data, and upstream definitions as far as needed to resolve the program's behavior. Inspect existing data, logs, or expected outputs when they clarify the contract. A referenced dependency is evidence for the requested scope. Document its behavior only where it affects that scope.
2. Trace each deliverable back to its inputs. Determine record grain, identifiers, required fields, reference populations, rule order, and the conditions that determine which records and fields reach each output. Check comments against executable behavior. Treat obsolete or commented-out rules as historical context only when relevant to the requested release.
3. Translate behavior into business rules, formulas, or decision tables. Capture exact thresholds and inclusivity, units, mappings, weights, denominators, and when each rule applies. Where results depend on matching or aggregation, specify keys, treatment of unmatched records and duplicate keys, aggregation grain, and ordering or tie-breaking. Check missing and special values, zero denominators or variance, empty groups, and rounding or truncation where they can affect results. For example, express a coverage filter as “retain measures with more than 100 nonmissing hospital scores,” including the boundary case of exactly 100.
4. Resolve implicit defaults and language semantics when they change results. Describe their observable effect, such as whether a missing score contributes to a denominator or how repeated keys are paired. Avoid assuming that a SAS merge behaves like a SQL join. If source and available evidence leave a behavior unresolved, state the specific uncertainty and its impact. Preserve confirmed legacy behavior and identify apparent defects without silently specifying a correction.

## Extract dataset schemas

Document external inputs, stage handoffs, and deliverables. Resolve dataset names and match artifacts to the active release and configuration. Trace temporary datasets when they affect a documented contract.

Use the bundled metadata-only extractor for matching `.sas7bdat` files. Set `SKILL_DIR` to this skill's absolute path and `DATASET_PATH` to the input file. Use Python with `pyreadstat` or set up a virtual environment at `SCHEMA_ENV`:

```sh
python3 -m venv "$SCHEMA_ENV"
"$SCHEMA_ENV/bin/python" -m pip install -r "$SKILL_DIR/requirements.txt"
"$SCHEMA_ENV/bin/python" "$SKILL_DIR/scripts/extract_schema.py" "$DATASET_PATH"
```

The helper returns ordered column descriptors as JSON. Use supplied PROC CONTENTS listings and active source to fill gaps such as informats or to recover attributes when a binary or reader is unavailable. Trace inherited attributes, declarations, generated fields, and KEEP, DROP, and RENAME operations. Use CSV headers to corroborate exported names and order. Label attributes observed, inferred, or unknown where it matters, and report disagreements between matching artifacts and source.

Put a schema table beside each documented dataset. State its resolved name, grain, keys, and evidence. List fields in stored order where known, with SAS type, length in bytes, format, informat, label, and business meaning as available. Document logical types and requiredness or missing-value rules separately where established. For data-dependent fields, give the generation rule and identify which fields were observed for the selected release.

## Write the Markdown file

Use the requested path or the repository's established specification location. If neither is given, write `docs/functional-specs/<program-stem>.md`, using a readable hyphenated filename. Use one document for the requested program or pipeline unless the user specifies a different deliverable.

Include the following where applicable:

- **Purpose and scope** with the business outcome and release or configuration.
- **Inputs** with the logical datasets, record grain, keys, required fields, and meanings of special values.
- **Processing rules** in dependency order, with formulas, mappings, eligibility criteria, and exceptions precise enough to implement.
- **Outputs** with each deliverable's grain, fields, inclusion criteria, and downstream meaning. Keep original field names or output names when they are part of the interface.
- **Acceptance examples** for behavior that is easier to verify with concrete inputs and expected outputs, such as a threshold boundary, a missing value, or a duplicate key. Mark synthetic examples as illustrative.
- **Open questions** only for behavior that remains unresolved and matters to reimplementation.

Keep the document focused on requirements. Omit SAS syntax, procedure and macro walkthroughs, intermediate work tables, and machine-specific paths unless an observable contract requires the detail. Use minimal source references when they help verify a rule.

## Verify

Compare each dataset schema, output, and result-changing rule in the specification against the active source and resolved dependencies. Check that the document gives an implementer enough information to reproduce ordinary results and relevant boundary cases. Mark unverified behavior accurately. Save the Markdown file and report its path.
