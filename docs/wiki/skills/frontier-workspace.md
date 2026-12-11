# Frontier Workspace

| Field | Value |
|---|---|
| Version | 0.2 |
| Date | 2026-12-06 |
| Author | AI assistant; AI-assisted documentation |
| Status | Maintained skill guide; optional offline Preview, no host acceptance |
| Scope | Explicit offline engagement checks, internal proposals and separate private record |
| References | [Catalogue](README.md), [Wiki](../README.md), [Current skill](../../../plugin/skills/frontier-workspace/SKILL.md), [Contract](../../../plugin/skills/frontier-workspace/references/workspace-contract.md), [Host hand-off](../../../plugin/skills/frontier-workspace/references/host-handoff.md), [Brandkit](../../brandkit/README.md) |

Check an engagement's supplied listing, then propose a layout without changing
sources or claiming a remote workspace exists.

![Neutral folder-open reference tile illustrating optional Frontier Workspace planning](../../brandkit/assets/frontier-workspace.png)

[SVG reference](../../brandkit/assets/frontier-workspace.svg).
Native icon: `FolderOpen`; documentation glyph: `folder-open` (licensed Fluent
Folder Open 24 Filled). The illustration is not a native custom-icon payload.
Current [1.13.0 is published](https://github.com/urruegg/frontier-envisioning/releases/tag/v1.13.0);
Workspace is optional Preview with
`requires_preview_ack=false`, not a financial acknowledgement or permission.

## Purpose and routing

Use “Plan the engagement workspace” or “Check the engagement workspace”.
Never invoke automatically after an engagement or PRD. Context belongs to
[Discovery](frontier-context-discovery.md), documents to
[Solution Design](frontier-solution-design.md), branding to
[Identity](frontier-agent-identity.md), simulations to
[UX](frontier-user-experience.md) and full starter ZIPs to
[Factory](frontier-software-factory.md). Core work needs none of these proposals.

## Inputs

- An explicit `frontier-workspace/1.0` recursive listing snapshot: exact
  customer/slug/engagement ID/root, observed date, pagination, permissions,
  three area paths and ordered file/folder references with classifications.
- The original **private** engagement record, including its separate
  unverified engine-room locator/record reference. Keep inputs read-only and
  outside output destinations; never attach the record to the review/share set.
- Explicit review date, nonnegative freshness bound and reviewed SHA256 of
  each raw input file. No default date, source, owner or access is inferred.

Project areas `golden_source`, `outcomes`, `internal_outcome` are distinct
inputs. Internal twins such as `99/_internal` belong under outcomes, **not**
in the private engine room. Partial/nonrecursive listings or unavailable
permissions mean unknown with null assessed counts, never absence.
The [standard template](../../../plugin/skills/frontier-workspace/templates/workspace-standard.json)
is illustrative, not automatically loaded authority.

## Steps and commands

This **synthetic replay**, from the repository root, uses the bundled
[listing](../../../plugin/skills/frontier-workspace/examples/caldova-listing.json)
and [record](../../../plugin/skills/frontier-workspace/examples/caldova-engagement.json).
It computes their actual raw hashes; it is not a completed run or host receipt.
For real work replace inputs, identity, date and freshness with reviewed values.

```powershell
$workspace = Resolve-Path plugin/skills/frontier-workspace
$listing = (Resolve-Path "$workspace/examples/caldova-listing.json").Path
$record = (Resolve-Path "$workspace/examples/caldova-engagement.json").Path
$listingHash = (Get-FileHash $listing -Algorithm SHA256).Hash.ToLowerInvariant()
$recordHash = (Get-FileHash $record -Algorithm SHA256).Hash.ToLowerInvariant()
$inputs = @(
  "--listing", $listing, "--engagement", $record,
  "--customer", "Caldova Industrial AG", "--slug", "caldova",
  "--engagement-id", "caldova-envisioning-01",
  "--root", "projects/caldova-envisioning-01",
  "--as-of", "2026-12-05", "--max-age-days", "0",
  "--expected-listing-sha256", $listingHash,
  "--expected-record-sha256", $recordHash
)
python -B "$workspace/scripts/check_workspace.py" @inputs
```

Inspect JSON stdout and the actual exit code. Continue only on `ok`/0.
`--root` is the relative host identity, not a local directory to create.
Read-only check accepts no output or replacement-link flags and repairs nothing.

Choose an existing authorised internal review parent and a **different private**
parent. Both new target directories below must be unused, nonoverlapping,
nonlinked and outside inputs; parents must already exist. Do not rely on a
folder name to establish privacy.

```powershell
$reviewParent = Read-Host "Existing authorised internal review parent"
$privateParent = Read-Host "Existing separately private record parent"
$review = Join-Path (Resolve-Path $reviewParent).Path "caldova-workspace-review-01"
$private = Join-Path (Resolve-Path $privateParent).Path "caldova-record-proposal-01"
python -B "$workspace/scripts/plan_workspace.py" @inputs --out-dir $review --private-out-dir $private
```

Plan alone optionally accepts `--workspace-url $reviewedHttpsUrl` when a person
explicitly supplies a replacement HTTPS link. Otherwise the old link survives.
Syntax does not authenticate a host, tenant or access. There is no `--force`,
network, customer-export or financial flag. In a skill-only install run from
`frontier-workspace` with `scripts/…`, actual absolute inputs and private targets;
do not depend on repository tools or an absent package-root README.

## Outputs

Success is `plan-only`/0, audience `internal`. Six review files:
`plan.json`, `outcome-index.json`, `kit/README.md`, `kit/owner-review.md`,
`instructions.md`, `report.json`. The **whole** merged
`engagement.proposed.json` goes only to the separate private destination.
Review completion is published last, after intended data bytes and the private
record; no private locator, reference or destination enters stdout/review files.

Operations preserve present areas or propose empty missing skeletons in
source/outcomes/internal order. Index references retain outcome item order,
spellings, classifications and sources; no content/README is copied or replaced.
Unknown root/nested provenance, legacy phase/files/dates and existing link remain
in the detached private record. Owners stay null and owner review required.

## Caldova example

The supplied snapshot preserves `GoldenSource/Workshop.md` as an internal source
reference and `99/Service/README.md` with its original classification/order.
It proposes only the missing `99/_internal` empty area. The separate synthetic
engine reference remains unverified and private; it is not another project area.

Conditional human hand-off can use **one shared proposed engagement identifier**
across four separate places: project folders, collaboration workspace, personal
Cowork project and private engine record. This is a planning convention, not a
forced rename, M365 Workspace assumption or provisioning API.

## Review and failures

Review exact identity, hashes, freshness, complete pages, known permissions,
conflicts and all intended bytes. Known conflicts stop even if other data is
unknown. Traversal, aliases, file-parent collisions, links/reparse points,
stale input and unsafe overlap fail rather than repair originals.
Invalid/unknown input exits 2 without outputs; I/O/partial publication exits 1.
Preserve prior good outputs and inspect reserved partial targets. Missing
`report.json` is not completion; choose fresh targets, never delete or overwrite
caller files. Repeated identical inputs/dates are intended to yield equal bytes.

Public guidance read on **5 December 2026**:
[Copilot Workspaces](https://support.microsoft.com/en-us/microsoft-365-copilot/copilot-notebooks-to-copilot-workspaces)
distinguishes team workspaces and personal projects;
[Pages/Notebooks permissions](https://learn.microsoft.com/microsoft-365/loop/cpcn-permission?view=o365-worldwide)
keeps individual chats private, describes possible linked-file access grants
and remaining restrictions, and does not support external Notebook sharing.
Verify actual rollout/access before hand-off; these sources are not tenant tests.

## Limits

No SDK/network, remote create/share/member/label changes, synchronisation,
owner/consent inference, finance operation or application generation.
Remote status remains `not-performed`; engine reference remains `unverified`.
Internal proposals are not customer exports and do not bypass audience
projection, Step 7 saves or actual content/IP/sharing review.
Metadata, maturity and harness selection prove neither approval nor a loader.
FinOps is source-only, not registered/copied/installed; follow the
[installed-relative boundary](../../../plugin/skills/frontier-envisioning/references/method.md#finops-not-included-in-1110).

**Back:** [Catalogue](README.md). **Next:** [data boundaries](../architecture-data.md)
or [conditional host hand-off](../../../plugin/skills/frontier-workspace/references/host-handoff.md).
