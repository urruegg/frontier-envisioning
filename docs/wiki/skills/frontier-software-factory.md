# Frontier Software Factory

| Field | Value |
|---|---|
| Version | 0.1 |
| Date | 2026-12-11 |
| Author | AI assistant; AI-assisted documentation |
| Status | C2 registration/compatibility guide; no RP or bootstrap implementation |
| Scope | Canonical 2.0 skill name, finite registration and static legacy-entry refusal |
| References | [Catalogue](README.md), [Wiki](../README.md), [Current skill](../../../plugin/skills/frontier-software-factory/SKILL.md), [Skill reference brandkit](../../brandkit/README.md) |

The 2.0 candidate registers `frontier-software-factory` as optional Preview.
C2 renames and registers the skill only. The retained legacy bootstrap command
returns a static compatibility refusal before reading or writing. Requirements
Package export and compatible bootstrap remain later, separately reviewed work.

![Neutral add-bot reference tile illustrating the reviewed starter handover of Frontier Agent Factory](../../brandkit/assets/frontier-agent-factory.png)

[SVG reference](../../brandkit/assets/frontier-agent-factory.svg).
Native icon: `Box`; documentation glyph: `bot-add`.
Optional Preview, `requires_preview_ack=false`; documentation illustration only.

## Purpose and routing

Use the name `frontier-software-factory` for explicit later Factory work.
Do not invoke it automatically after a PRD or assume that registration grants
an export capability.
PRD/design/ADRs go to [Solution Design](frontier-solution-design.md), HTML to
[Blueprint](frontier-blueprint.md), and scoped Work IQ evidence to
[Discovery](frontier-context-discovery.md).
“Set up a repo” needs clarification: document scaffolding or full offline ZIP?
Live repository setup, application code, tenant operations and deployment are
not this skill.

## Inputs

- C2 does not define a new request surface.
- Historical `frontier-agent-factory-request/1.0` files remain compatibility
  data, not a claim that the 2.0 Requirements Package producer exists.
- Installed-copy inspection may identify an old `frontier-agent-factory`
  directory for human removal; the installer performs no deletion.

Read the [handover contract](../../../plugin/skills/frontier-software-factory/references/handover-contract.md),
[fixed template profile](../../../plugin/skills/frontier-software-factory/references/template-profile.json)
and [synthetic Caldova request](../../../plugin/skills/frontier-software-factory/examples/caldova-handover.json)
before authoring. The latter's receipts/approvals and tiny fixture checksum
are not real approval, acquisition or authentic upstream bytes.
Declare all eight receiver roles per solution; PRD/design cannot be N/A.
The retained `finops` role is compatibility metadata, not an installed cost
engine or a reason to invent zero budgets/false N/A.

## Steps and commands

1. Route an explicit Factory request to the installed
   `frontier-software-factory` skill without renaming historical source/schema
   IDs or the old receiving pin.
2. Run the retained entry point only to observe the bounded compatibility
   response:

   ```powershell
   python plugin/skills/frontier-software-factory/scripts/export_factory.py
   ```

3. Expect `FACTORY_BOOTSTRAP_UNAVAILABLE` before argument parsing, input reads
   or writes. Treat this as a compatibility refusal, not an export result.

There is no execute/network/force/skip-profile/drop option. Ordinary
non-financial export has no finance-acknowledgement requirement; a flag cannot
supply missing financial owner validation.

## Outputs

C2 produces no Requirements Package or repository archive. Its output is a
structured static refusal. Package installation metadata includes ten current
skills with `frontier-software-factory`, excludes FinOps and separately reports
an old installed Factory copy for human removal.

## Caldova example

For Caldova, a request remains at the compatibility boundary: confirm the new
registered name, observe the static refusal and wait for the later Requirements
Package contract. The retained handover example is historical fixture data and
must not be presented as C2 output.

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

Preview remains distinct from provider/host maturity. C2 registration grants no
repository, tenant, transfer, IP, budget or deployment permission and starts
no governed work units. Receiver prerequisites are Python 3.12+ and Node 24
LTS; this producer does not install them. First receiver host profile is
GitHub.com/GitHub Enterprise Cloud, not native Azure DevOps or GHES certification.
Public visibility and M365 read access are not transfer clearance.

**Back:** [Catalogue](README.md). **Next:** receiving-team review under the
[contract](../../../plugin/skills/frontier-software-factory/references/handover-contract.md),
or [troubleshooting](../troubleshooting.md).
