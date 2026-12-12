# Frontier Software Factory

| Field | Value |
|---|---|
| Version | 0.2 |
| Date | 2026-12-12 |
| Author | AI assistant; AI-assisted documentation |
| Status | Current unreleased 2.0 guide; RP/migration/baseline/board are implemented; bootstrap remains blocked |
| Scope | Package-first handover, independent engineering evidence and explicit receiver boundary |
| References | [Catalogue](README.md), [Wiki](../README.md), [Current skill](../../../plugin/skills/frontier-software-factory/SKILL.md), [Skill reference brandkit](../../brandkit/README.md) |

The 2.0 candidate registers `frontier-software-factory` as optional Preview.
It exports reviewed Requirements Packages, explicitly migrates supported 1.x
intake to a new draft and reports independent Capability Baseline evidence in
the Blueprint. The legacy repository-bootstrap command still returns a static
compatibility refusal before reading or writing because the actual renamed
receiver is not validated.

![Neutral add-bot reference tile illustrating the reviewed starter handover of Frontier Agent Factory](../../brandkit/assets/frontier-agent-factory.png)

[SVG reference](../../brandkit/assets/frontier-agent-factory.svg).
Native icon: `Box`; documentation glyph: `bot-add`.
Optional Preview, `requires_preview_ack=false`; documentation illustration only.

## Purpose and routing

Use the name `frontier-software-factory` for explicit RP, migration, baseline
or board work.
Do not invoke it automatically after a PRD or assume that registration grants
an export capability.
PRD/design/ADRs go to [Solution Design](frontier-solution-design.md), HTML to
[Blueprint](frontier-blueprint.md), and scoped Work IQ evidence to
[Discovery](frontier-context-discovery.md).
“Set up a repo” needs clarification: document scaffolding or full offline ZIP?
Live repository setup, application code, tenant operations and deployment are
not this skill.

## Inputs

- A strict `frontier-requirements-package/1.0` plus exact package-set/profile
  bindings and reviewed source/baseline roots.
- An optional independent `frontier-capability-baseline/1.0`.
- Explicit attachment sharing approvals and fresh output destinations for
  export.
- Supported legacy intake plus a complete explicit mapping for migration.
- Installed-copy inspection may identify an old `frontier-agent-factory`
  directory for human removal; the installer performs no deletion.

Read the
[RP contract](../../../plugin/skills/frontier-software-factory/references/requirements-package-contract.md),
[export contract](../../../plugin/skills/frontier-software-factory/references/requirements-export.schema.json)
and
[baseline contract](../../../plugin/skills/frontier-software-factory/references/capability-baseline-contract.md).
Historical 1.x intake/profile files remain source-compatibility records, not
current RP authority.

## Steps and commands

1. Export a reviewed RP:

   ```powershell
   python plugin/skills/frontier-software-factory/scripts/export_requirements.py `
     --request request.json --source-root originals --baseline-root reviewed `
     --out-dir Caldova-RP-r1 --receipt Caldova-RP-r1.receipt.json
   ```

2. For a supported legacy intake, invoke `migrate_requirements.py` with the
   exact mapping. It writes a new unsigned draft and inherits no authority.
3. Supply a strict Capability Baseline to the optional Blueprint
   `software_factory` block. `frontier-blueprint` validates and renders the
   read-only board.
4. For repository bootstrap, run only the retained refusal entry. Expect
   `FACTORY_BOOTSTRAP_UNAVAILABLE` before input reads or writes.

There is no execute/network/force/skip-profile/drop option. Ordinary
non-financial export has no finance-acknowledgement requirement; a flag cannot
supply missing financial owner validation.

## Outputs

Export produces canonical RP JSON, deterministic Markdown and an external
receipt. Migration produces a new draft RP, Markdown and lineage receipt.
The Blueprint build contains only a derived read-only board. No route
authenticates live engineering state or creates a repository.

## Caldova example

The bundled Caldova RP, baseline and view show one synthetic selected package,
its ownership/readiness gaps and independent engineering evidence. They are
offline examples, not delivery, receiver, approval or release evidence.

## Review and failures

Historical producer source ZIP limits were **32 MiB compressed, 64 MiB decoded, 4,096 members**;
receiver files **16 MiB each**, intake JSON **1 MiB**, and **one shared
64 MiB originals-plus-baselines budget**. Final repository: **128 MiB
expanded, 4,096 members**, including generated files. Source ZIP compression
supports STORE/DEFLATE only.
Unsafe paths, collisions, links/reparse points, corruption, missing helpers
and unsupported files fail without replacing the previous good ZIP.
Ordinary `.md`, `.txt`, `.json`, `.pdf`, `.docx`, `.xlsx`, `.pptx`, `.csv`
are supported; HTML/ZIP/Turtle needs an actually reviewed JSON/Markdown
equivalent, not renaming or silent omission.
`FACTORY_BLUEPRINT_FINANCIAL_CONTEXT` refuses a derived Blueprint context;
obtain legitimate compatible originals/projections upstream, never strip it.
Unknown/incomplete discovery is not evidence of no release.

## Limits

Preview remains distinct from provider/host maturity. Registration and
successful local export grant no repository, tenant, transfer, IP, budget or
deployment permission and start no governed work units. The required actual
renamed receiver is blocked; the retained 1.x fixture and old source pin are
not compatibility proof.
Public visibility and M365 read access are not transfer clearance.

**Back:** [Catalogue](README.md). **Next:** receiving-team review under the
[contract](../../../plugin/skills/frontier-software-factory/references/handover-contract.md),
or [troubleshooting](../troubleshooting.md).
