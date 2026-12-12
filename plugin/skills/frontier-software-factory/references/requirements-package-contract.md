# Requirements Package contract

This contract implements the approved Software Factory 2.0 C0 subset for one
Requirements Package (RP). It is passive, offline and schema-versioned
independently from the 2.0.0 product. It does not allocate requirements IDs,
validate WBS coverage, establish readiness, create implementation Tasks or
declare engineering status.

## Package authority

The canonical identity is:

1. `schema`: exactly `frontier-requirements-package/1.0`
2. `rp_id`: `RP-YYYY-nnn`
3. `revision`: positive integer
4. `supersedes`: `null` or exact `{rp_id,revision}`
5. `domain`: one authored reference
6. `handover_scope`: non-empty scalar
7. `naming_profile`: exact `{profile_id,revision}` binding

An identity, domain or hand-over-scope change cannot reinterpret a supplied
revision. A superseding same-RP record must name an earlier positive revision.
Feature IDs, WP IDs and acceptance IDs remain authored; C3 does not renumber
them.

## Source references

An authored reference is exact:

```text
id,source,source_version
```

A cross-package acceptance reference is exact:

```text
id,source,source_version,rp_id,rp_revision
```

Both RP qualification fields are present together or absent together. `rp_id`
uses `RP-YYYY-nnn` and `rp_revision` is positive. Duplicate authored IDs in the
same Feature, acceptance or Work Package source namespace are invalid.

## Package records

The strict top-level order is:

```text
schema,rp_id,revision,supersedes,domain,handover_scope,naming_profile,
features,acceptance,work_packages,material_inventory
```

`business_signoff` is optional and, when present, is the final field.

- A Feature contains exactly `id,source,source_version,domain`; its Domain is
  scalar and matches the package Domain.
- An acceptance criterion contains exactly
  `id,source,source_version,feature`.
- A Work Package contains exactly
  `id,source,source_version,subsystem,coverage`; its Subsystem is scalar.
- A coverage edge contains exactly `{acceptance,role}`, where `role` is
  `PRIMARY`, `CONTRIBUTOR` or `REFERENCE`. C3 validates shape only; exactly-one
  PRIMARY and dangling-reference checks belong to A1.
- Inventory entries use exact order
  `path,role,classification,sha256,bytes,mode`. `path` is a portable
  POSIX-relative path, the complete UTF-8 value is at most 4,096 bytes and each
  component is at most 255 bytes. `bytes` is non-negative and `mode` is
  exactly `0644`.

Unknown fields, wrong types, present null values outside the declared unions and
unsupported schema values are malformed. No field receives an implicit default.

## Draft and sign-off

Absent `business_signoff` means draft. A present sign-off has exact order:

```text
role,date,disposition,evidence,rp_id,rp_revision,scope,
material_inventory_sha256
```

`date` is RFC3339, disposition is `approved` or `rejected`, RP identity and
scope must match the package, and `material_inventory_sha256` is the lowercase
SHA256 of canonical inventory JSON including its final LF. The value is a
consistency check, not an authentication claim. Malformed or mismatched sign-off
fails with `SF2_SIGNOFF_INVALID`.

## Canonical JSON and projection

Canonical JSON is UTF-8, LF-only, two-space-indented and ends with one LF.
Unicode is emitted directly. Known object fields retain the declared order;
inventory is sorted by the UTF-8 bytes of `path`. Numbers must be finite and
integers use canonical decimal spelling. Validation returns detached data and
does not mutate the supplied package.

`requirements_projection.markdown` produces Markdown from canonical JSON only.
`verify_projection` accepts byte-for-byte matching Markdown and otherwise fails
with `SF2_PROJECTION_MISMATCH`; Markdown is never repaired or promoted to an
authority.

Requirements and Factory customer projections always apply the N1 naming
profile. If the caller omits it, they resolve the bundled canonical profile;
internal reporting requires an explicit profile. Markdown, byte verification
and export metadata all perform this check before returning customer bytes.

For `frontier-requirements-package/1.0`, generated prose is the exact
`handover_scope` path. Machine IDs, authored reference provenance, inventory
paths/role classes and business-sign-off evidence are exempt only at their
explicit C3 schema paths. `frontier-context/1.0` additionally exempts a quote
only on its actual attributed `sources` or `facts[].evidence` path.
`history`, provenance, licence or quote-shaped keys in unrelated or extra schema
paths create no exemption. A whole-document flag cannot clear neighbouring
prose, and sharing/classification checks remain independent.

Internal findings contain the preferred term, applicability and a sanitised
path. Arbitrary object keys are represented by a fixed `[object]` segment;
only recognised static key names and array indices are emitted. Customer
violations return the static `SF2_NAMING_INVALID` code without payload values.

## Static errors

| Category | C3 use |
|---|---|
| `SF2_PACKAGE_INVALID` | Package shape, identity or inventory invalid |
| `SF2_REFERENCE_INVALID` | Qualification or supplied-package reference invalid |
| `SF2_PROFILE_REQUIRED` | Exact supplied profile binding is missing or mismatched |
| `SF2_SIGNOFF_INVALID` | Present sign-off is malformed or mismatched |
| `SF2_PROJECTION_MISMATCH` | Markdown is not the exact canonical projection |
| `SF2_NAMING_INVALID` | Customer generated text violates the supplied profile |

WBS, readiness, baseline, HTML and export validation are owned by later
approved tasks.
