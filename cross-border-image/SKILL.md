---
name: cross-border-image
description: Plan, generate, edit, resize, and quality-check cross-border ecommerce product images for Amazon, Shopify, marketplaces, ads, and product-detail pages. Use when Codex must turn product photos and verified product information into main images, lifestyle scenes, infographics, A+ content, multi-image listing sets, SKU variants, competitor-inspired compositions, or multi-platform image adaptations while preserving product identity and preventing unsupported claims.
---

# Cross-Border Ecommerce Images

Build production-ready ecommerce image plans and assets while keeping product facts separate from visual references.

## Core rule

Treat product evidence as the only source of product truth. Treat reference images only as sources of composition, lighting, palette, atmosphere, and layout. Never copy a reference product's identity, brand, specifications, certifications, claims, accessories, or protected creative elements.

## Workflow

1. Inventory all supplied files and assign each one a role: product evidence, packaging evidence, specification evidence, brand asset, visual reference, or output example.
2. Extract facts into `product-facts.json` using `assets/product-facts.template.json`. Mark uncertain facts explicitly; never silently infer commercial claims.
3. Ask only for missing information that materially changes product identity, compliance, required text, platform, or deliverable count.
4. Select a workflow from `references/workflows.md` and create a shot list before generating images.
5. Build each prompt in this order: purpose, canvas, product fact lock, scene, composition, lighting, materials, text/layout, allowed changes, forbidden changes, output requirements.
6. Generate drafts economically when iteration is expected; reserve higher quality for approved hero images, small text, fine product details, and final infographics.
7. Inspect every output against `references/qa-checklist.md`. Retry only failed images and state the defect being corrected.
8. Save source facts, prompts, outputs, and QA decisions separately so another computer or operator can reproduce the result.

## Fact lock

Preserve visible geometry, colors, materials, logo placement, controls, ports, labels, included components, packaging, and confirmed specifications. Do not invent certifications, measurements, performance, compatibility, warranties, rankings, reviews, discounts, or accessories.

If a requested claim lacks evidence, omit it or label it as awaiting confirmation. If evidence conflicts, stop the affected image and report the conflict.

Read `references/product-facts-schema.md` when creating or reviewing product facts. Run `scripts/validate_product_facts.py <product-facts.json>` before producing a final batch.

## Prompt requirements

For every image, state:

- Marketplace purpose and target audience.
- Exact aspect ratio or pixel size.
- Product attributes that must remain unchanged.
- Permitted scene, camera, and lighting changes.
- Exact on-image text, language, hierarchy, and safe margins.
- Negative constraints covering extra parts, distorted geometry, false text, copied branding, watermarks, and unsupported claims.

When editing an existing product image, repeat both the allowed changes and the elements that must remain unchanged in every iteration.

## Deliverables

Return or save:

- `product-facts.json`
- A numbered image plan with purpose and dimensions.
- One prompt per image.
- Generated or edited assets using stable filenames.
- A QA report listing pass, retry, or needs-confirmation.

Do not call a batch complete while any required image remains unverified.
