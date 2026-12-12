# Legacy Requirements Package migration

Use migration only when the user explicitly supplies a legacy intake, an exact
mapping and the source-root originals. Normal Requirements Package export does
not migrate, delete or replace an installed legacy copy.

## Supported input

The legacy file must conform to
`plugin/skills/frontier-software-factory/references/intake.schema.json` with
`schema_version` `1.0`. The migration validates the selected-solution,
requirement, issue, artifact and review relationships used by the installed
1.x factory contract. Every current `provided` source path must exist below
`--source-root`, have no reparse/symbolic link or extra hard link, and match its
recorded original SHA256. Review-baseline paths and hashes are retained as
lineage; this command cannot verify unavailable baseline or historical files
because no baseline root or history bundle is an input.

The command never authenticates the old reviewer, acquisition, permission or
classification. `accepted`, `rejected`, `needs-clarification`, review rationale,
operate claims, approval objects and old transfer decisions remain historical
facts only. The new package inherits none of them.

## Mapping

The mapping is exact input, not a permission decision. It must have this shape:

```json
{
  "schema": "frontier-requirements-migration/1.0",
  "legacy": {
    "schema_version": "1.0",
    "intake_id": "caldova-intake"
  },
  "rp_id": "RP-2026-001",
  "revision": 1,
  "domain": {
    "id": "domain-service-operations",
    "source": "caldova-domain-register",
    "source_version": "migrated-1"
  },
  "handover_scope": "migrated-service-review-draft",
  "solutions": {
    "caldova-service": {
      "subsystem": {
        "id": "subsystem-service-portal",
        "source": "caldova-solution-design",
        "source_version": "migrated-1"
      }
    }
  },
  "requirements": {
    "fr-001": {
      "feature": {
        "id": "fr-001",
        "source": "legacy-intake:caldova-intake",
        "source_version": "1.0"
      },
      "acceptance": [
        {
          "legacy_index": 0,
          "id": "AC-001",
          "source": "legacy-intake:caldova-intake",
          "source_version": "1.0"
        }
      ],
      "work_package": {
        "id": "WP-001",
        "source": "legacy-intake:caldova-intake",
        "source_version": "1.0"
      }
    }
  }
}
```

All selected legacy solutions and requirement IDs must be mapped exactly once.
Every legacy acceptance-criterion index must be mapped exactly once, and
subsystems, feature IDs, acceptance IDs, work-package IDs, sources and source
versions must be explicit. A legacy requirement ID is retained as its feature
ID; migration does not slugify or renumber it. Acceptance criteria had no
authored legacy IDs, so the mapping supplies their new stable IDs. Missing,
extra or duplicate mappings fail rather than receiving a fallback.

The command uses the installed Software Factory naming profile. Domain, scope,
RP identity and subsystem selection come only from the mapping. The mapping
cannot confer consent, business approval, implementation authority or delivery.

## Command

```text
python <installed-skill>/scripts/migrate_requirements.py \
  --legacy legacy.json \
  --mapping mapping.json \
  --source-root originals \
  --out-dir Caldova-RP-migrated \
  --receipt Caldova-RP-migrated.receipt.json
```

All five paths are required and local. `--out-dir` and `--receipt` must be new,
non-overlapping destinations outside the inputs and source root. The command
never applies a migration to the originals or to an installed legacy package.

## Output

The new directory contains only:

- `requirements-package.json`
- `requirements-package.md`

The canonical JSON passes the current Requirements Package validator and is a
new **draft**. It has no `business_signoff` or `capability_baseline`, no copied
approval, no recorded delivery and six explicit `to-confirm` readiness gaps.
No requirements artefact, application, repository, issue or implementation task
is generated.

The external receipt contains:

- the legacy intake identity, supersession pointer and file hash;
- the mapping hash;
- the historical review status with `review_status_inherited: false`;
- original current source paths, artifact IDs, roles, actual source hashes,
  declared baseline paths/hashes, classifications and transformation kinds; and
- the generated output inventory and status `migration-draft`.

Source files are read to verify their recorded hashes but are not copied into
the new RP. Baseline hashes are lineage only and are marked
`baseline_sha256_verified: false`. A copied original ancestry or classification
does not clear it for sharing. No historical input file is rewritten or moved.

## Refusals and next review

Unsupported legacy schemas, missing originals, changed original bytes, missing
or ambiguous maps, invalid C3 package references, unsafe aliases, hardlinks,
existing destinations and publication failures return `SF2_EXPORT_INVALID`.
Validation writes no deliverable. A late failure publishes no success receipt and
rolls back only the newly created RP output directory.

After migration, an accountable owner must provide a separate new business
review, current sharing approval, current baseline evidence if applicable and
answers to the six readiness gaps. A migration receipt is not proof of review,
receiver compatibility, capability, delivery, sign-off or application.
