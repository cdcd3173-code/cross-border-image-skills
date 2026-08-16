# Product facts schema

Use `assets/product-facts.template.json` as the canonical structure.

## Evidence rules

- Record only facts visible in supplied product/packaging images or stated in authoritative user-provided material.
- Add a source note for commercial claims and specifications.
- Put ambiguous observations in `uncertain_facts` rather than confirmed fields.
- Keep `forbidden_inventions` populated throughout the project.
- Create a separate fact file for every SKU when color, components, packaging, labels, or specifications differ.

## Minimum readiness

A final image batch requires:

- A stable product identifier.
- At least one usable product evidence image.
- Confirmed visible shape and primary color.
- Confirmed included components when package contents are shown.
- Exact approved spelling for all brand and on-image text.
- A declared target platform and output dimensions.

Missing optional marketing information does not justify invention; design around it.
