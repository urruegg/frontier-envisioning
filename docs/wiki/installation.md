# Install and verify an exact package

| Field | Value |
|---|---|
| Version | 0.3 |
| Date | 2026-12-06 |
| Author | AI assistant; AI-assisted documentation |
| Status | Maintained technical guide; actual host installation not performed here |
| Scope | Published 1.13.0 integrity, staging, historical versions and independent host checks |
| References | [Wiki](README.md), [Packaged host procedure](../../plugin/README.md#for-copilot-cowork-how-to-install-this-plugin), [Preflight interface](../../plugin/install/prepare_install.py), [Getting started](../getting-started.md#install-in-copilot-cowork) |

Know which bytes you installed and whether the host can actually use them.
A successful Python preflight verifies files, not a Cowork installation,
OneDrive sync, permissions or organisation catalogue publication.

## Obtain the right version

For the latest published version, download
[frontier-envisioning-plugin-1.13.0.zip](https://github.com/urruegg/frontier-envisioning/releases/download/v1.13.0/frontier-envisioning-plugin-1.13.0.zip)
and its [SHA256SUMS.txt](https://github.com/urruegg/frontier-envisioning/releases/download/v1.13.0/SHA256SUMS.txt).
Compare the ZIP's actual SHA-256 with that exact checksum row; in PowerShell,
`Get-FileHash "frontier-envisioning-plugin-1.13.0.zip" -Algorithm SHA256`
reads the downloaded local file. Keep the published assets immutable.
The release contains ten skills/eight GA including optional UX, with optional
Preview Factory/Workspace. Historical 1.12.0 keeps its nine-skill inventory
and original Preview UX metadata.
Current 2.0.0 source instead registers `frontier-software-factory` with RP
export/migration, baseline and board routes. Its bootstrap entry alone returns
`FACTORY_BOOTSTRAP_UNAVAILABLE` before I/O.

**1.13.0 is published**, 886,447 bytes/SHA256
`eed1aa6c4d43b1d92975bd619f37b860d05b69dfd5d227d6d480156acc887687`.
Require the exact release bytes and reviewed source; an older candidate hash
or passing baseline is not proof. Source maintainers can generate
`dist/frontier-envisioning-plugin-1.13.0.zip` with
`python tools/dev.py package` from the repository root, using the
[existing tooling](engineering.md). Generation is not final validation.
Do not invent a release URL, attach the engineering bundle or substitute a
repository source archive.

## Preflight before any save

Start a fresh Cowork chat, attach the exact ZIP and request
**Install the Frontier PlugIn**. Check the actual available host capabilities
and approval prompts. The following local commands are read-only examples,
not host calls. First extract the normal ZIP tree through an authorised
capability into `quarantine/frontier-plugin`; that directory must contain
`manifest.json`, `install/` and `skills/` directly.

Run from the local workspace root, not `plugin/` in a source checkout:

```powershell
python quarantine/frontier-plugin/install/prepare_install.py --root quarantine/frontier-plugin
```

`--root` must identify the actual extracted package. There is no fallback to
the script's own directory. Require exit 0 and `package_verified=true`.
Package-only output has `staged_verified=false`, `copy_calls=[]` and null
skill save sources. This authorises no save.

For the current 2.0.0 source candidate, after actual authorisation use the
available host/workspace filesystem capability to stage **all ten complete
candidate skills** as case-exact direct children
`working/frontier-envisioning`, `working/frontier-context-discovery`,
`working/frontier-blueprint`, `working/frontier-solution-design`,
`working/frontier-agent-identity`, `working/frontier-value-case`,
`working/frontier-process`, `working/frontier-software-factory` and
`working/frontier-user-experience` and `working/frontier-workspace`.
Eight are GA, including optional Process/UX; Software Factory/Workspace are
optional Preview. This is the current 2.0 list. For the immutable 1.13.0 ZIP,
retain historical `frontier-agent-factory`; for 1.12.0 retain its original
nine-skill inventory. FinOps is not registered, copied or installed.

Each selected draft must be clean, with no stale/cache/temporary files, and
must not overlap the package. Preserve unrelated working siblings and user
configuration; do not perform broad deletion. If Python reads skill trees,
set `$env:PYTHONDONTWRITEBYTECODE = "1"` before those reads.

```powershell
python quarantine/frontier-plugin/install/prepare_install.py --root quarantine/frontier-plugin --staged-root working
```

Require exit 0 and **both** verification booleans true before any save.
The shared staged root is named exactly `working`; nested package paths
are never save sources. Every recursive inventory, version and hash must
match. The budget is at most **20 files besides only root `SKILL.md`**:
nested `SKILL.md` counts, and unexpected files fail even below the budget.
Identity has 21 total files/20 extras. Do not edit hashes, rename skills or
silently filter caches to make a package pass.

## Save, compare, sync and test separately

1. Review and authorise each actual whole-skill save from `working/<name>`
   to OneDrive `Documents/Cowork/skills/<same name>`. Where the host really
   exposes `CopyArtifact`, its documented user-surface destination is
   `skills/<same name>` with recursive whole-skill replacement. Preflight
   `copy_calls` are guidance strings, not executed calls.
2. Keep **ten real successful skill save receipts**. `copied` includes root
   `SKILL.md`; `skipped` is not an additive count. On decline/failure, stop
   further saves, record individual outcomes and read the retained old state
   where possible. Partial installation is not success.
3. Resolve the actual locally readable installed skills root. For example,
   after assigning `$installedRoot` to that real directory, run:

   ```powershell
   python quarantine/frontier-plugin/install/prepare_install.py --root quarantine/frontier-plugin --staged-root working --installed "$installedRoot"
   ```

   Reconcile every receipt with exact installed inventory/version/hash
   equality for every skill. `installed_equal` must be true for all ten;
   null or `installed_problems` means unresolved evidence. `new`, `update`
   or `reinstall` is advice, not a save receipt. Python still reports
   installation and sync as `not-verified`.
4. Verify actual OneDrive sync independently through the available host.
   Equal local bytes do not prove cloud sync.
5. Only after sync, start another fresh chat. Collect structure/health and
   explicit/vague routing evidence for the same ZIP. Try a synthetic
   Blueprint demo, an identity demo, scoped envisioning, PRD-only and
   explicitly requested UX and Workspace check/plan. “Set up a repo” should
   trigger clarification; PRD-only must invoke neither Factory nor Workspace.
   The current Software Factory routes export/migrate/report/show, while
   repository bootstrap returns `FACTORY_BOOTSTRAP_UNAVAILABLE` before I/O.

Record package, staged drafts, saves, installed equality, sync and fresh-chat
health as separate results. Missing tools or read access leave the affected
check unavailable, not passed. Installer exit 1 means invalid files/schema/
tree/staging; exit 2 means usage or missing explicit-root inventory.

FinOps is not installed and an older copy is not automatically removed.
Installation grants no financial acknowledgement, source transfer, business
action or tenant permission. Organisation roll-out needs its own administrator
review. Public visibility does not clear internal material.

**Back:** [Wiki](README.md). **Next:** [prepare the engagement](method.md).
**On failure:** [bounded troubleshooting](troubleshooting.md).
