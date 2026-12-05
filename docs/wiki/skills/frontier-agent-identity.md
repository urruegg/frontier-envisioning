# Frontier Agent Identity

| Field | Value |
|---|---|
| Version | 0.1 |
| Date | 2026-12-05 |
| Author | AI assistant; AI-assisted documentation |
| Status | Maintained skill guide; names and branding require actual review |
| Scope | GA customer-agent names, colours, icons, kit validation and bounded stamping |
| References | [Catalogue](README.md), [Wiki](../README.md), [Current skill](../../../plugin/skills/frontier-agent-identity/SKILL.md), [Skill reference brandkit](../../brandkit/README.md) |

Make proposed agents recognisable across environments, while keeping technical
names stable and brand decisions traceable.

![Neutral contact-card reference tile illustrating a recognisable agent profile for Frontier Agent Identity](../../brandkit/assets/frontier-agent-identity.png)

[SVG reference](../../brandkit/assets/frontier-agent-identity.svg).
Native icon: `PaintBrush`; documentation glyph: `contact-card`.
GA, not optional; documentation illustration only, not native icon loading.

## Purpose and routing

Use “Name the Caldova agents”, “Review DEV/TEST names” or “Build the identity
kit demo for Caldova”. Route general HTML to [Blueprint](frontier-blueprint.md)
and PRD/architecture to [Solution Design](frontier-solution-design.md).
A corporate logo, illustration or image-generation request is not this skill's
identity kit, and agent creation/deployment is not performed here.

## Inputs

- **Required:** the correct engagement's reviewed Blueprint or existing
  proposal, and authored/reviewed
  `frontier-agent-identity/1.0` config plus `frontier-agent-palette/1.0`
  for kit production.
- **Brand evidence:** customer brand guide/portal, customer-authored Office
  theme, website evidence, or disclosed Blueprint-colour proposals when no
  authoritative brand source exists. Extraction uses `frontier-brand/1.0`.
- **Optional:** allowed customer logo, publisher prefix, environment sequence
  and actual workshop `identity_feedback`.

Read the [identity method](../../../plugin/skills/frontier-agent-identity/references/identity-method.md)
and [config schema](../../../plugin/skills/frontier-agent-identity/kit/config/agent-identity.schema.json).
The existing [Caldova config](../../../plugin/skills/frontier-agent-identity/examples/caldova-agent-identity.json)
and [palette](../../../plugin/skills/frontier-agent-identity/examples/caldova-palette.json)
are synthetic proposals, not actual brand or process-owner approval.

## Steps and commands

1. For real work, collect brand evidence first. From the **repository root**,
   an actually supplied authorised Office deck can be extracted with:

   ```powershell
   python plugin/skills/frontier-agent-identity/scripts/read_office_theme.py working/frontier/caldova/customer-template.pptx --out working/frontier/caldova/brand.json
   python plugin/skills/frontier-agent-identity/scripts/seed_identity.py --blueprint working/frontier/caldova/blueprint.normalized.json --brand working/frontier/caldova/brand.json --out-dir working/frontier/caldova/identity-config
   ```

   These commands require that real deck/Blueprint; they do not acquire them.
   Record brand evidence IDs and inspect the generated `seed-report.md`.
2. Review PO meaning/tokens, natural shortened domains, publisher prefix,
   colours and environments (N-1–N-6). Edit authored tokens/config, never the
   generated `derived` block. Confirm at least 4.5:1 contrast.
3. For a **synthetic demonstration instead**, review the existing example
   config/palette and use this real kit interface:

   ```powershell
   python plugin/skills/frontier-agent-identity/scripts/make_kit.py --config plugin/skills/frontier-agent-identity/examples/caldova-agent-identity.json --palette plugin/skills/frontier-agent-identity/examples/caldova-palette.json --out build/wiki-caldova-identity --zip "Caldova - agent identity package v1.0"
   ```

4. Read actual validator/test output; fix config and rebuild on failure.
   Rebuild the Blueprint with reviewed `--identity-config` and `--palette`
   to align its displayed names and colours. Review the complete customer set.
5. The receiving build team may inspect the kit's
   [stamping interface](../../../plugin/skills/frontier-agent-identity/kit/scripts/stamp_identity.py).
   From the **generated kit root**, after a real solution export/unpack,
   `python scripts/stamp_identity.py --env TEST --solution-dir "out/unpacked/CaldovaSolution"`
   is a dry run. Review matches and the first real export before separately
   authorising `--apply`; this is not tenant deployment.

Installed usage runs from `frontier-agent-identity` with `scripts/…`,
`examples/…`, actual absolute input/output paths and Blueprint as
`../frontier-blueprint`. `make_kit.py` replaces its output folder: choose a
fresh demonstration destination, never a reviewed artefact directory.

## Outputs

Kit config, naming/colour documentation, catalogue, validators/tests, stamping
scripts and pipeline templates, plus the requested ZIP beside the kit folder.
Colour icons are 192 × 192 and 32 × 32 per environment, outline 32 × 32,
cards 1200 × 630; SVG sources are retained. Icon PNG rendering is stdlib;
card/visual PNG copies depend on existing conversion support.
Technical names are environment-neutral; only user-facing names/descriptions/
icons carry non-production markers. Templates are passive handover, not running pipelines.

## Caldova example

Compare proposed `Service Report DEV`, `Service Report TEST` and production
`Service Report`. The same schema/solution identifiers should travel between
environments rather than acquiring DEV/TEST suffixes. Review the synthetic
Service colour and glyph with the fictitious process-owner role; retain N-3
prefix and N-5 brand confirmation as proposals until real review occurs.
This is Caldova demonstration branding, not Frontier's corporate brand.

## Review and failures

Unknown PO/journey/glyph requires correction of the named config entry, not
a substitute icon. Validator failures identify naming, dimension, contrast
or file drift; rebuild generated artefacts after correction.
No brand source means a disclosed fallback proposal and open N-5, not invented
colours. Missing converter means SVG-only cards/visuals are reported honestly.
Wrong-customer Blueprint requires a stop. Never treat a generated “reviewed”
example status or successful unit test as customer approval.

## Limits

Branding does not provision Entra, create agents, tag deployed resources or
grant access. The separate skill-reference brandkit is not this customer kit
and demonstrates no native custom-icon loading. Retain licences and product-icon
terms; customer projection/public visibility is not external/IP clearance.

**Back:** [Catalogue](README.md). **Next:** [UX/identity walkthrough](../ux-identity.md)
or [rebuild Blueprint](frontier-blueprint.md).
