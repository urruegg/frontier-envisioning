# Agent identity method

How the kit names, colours and draws a customer's agents, and why. Generalised from an Innovation Hub HR engagement (October 2026) where the customer asked for one naming rule for 37 agents across development, test and production. Microsoft facts checked on 30 October 2026; sources at the end.

## 1. The naming rule

```text
Display name = <PO> <Domain> [<Scope>] [<ENV>]
  PO      process-owner area: the business area that owns the process (Recruiting, Procurement, Service)
  Domain  what the agent does, 1-3 words (Job Posting, Guided Buying, Report)
  Scope   optional ISO country code, only when the process itself is country-specific (CH)
  ENV     the non-production environment (DEV, TEST, UAT ...); nothing in production
```

Why it works: the first words tell users which area stands behind the agent, the next words what it does, and only a test build carries an environment word. Production names stay clean in Microsoft 365 Copilot, Teams and the agent store.

**`<PO>` is an assumption to confirm.** Customers often say "PO" without defining it: process owner, product owner or a fixed prefix. The kit assumes the process-owner area and lists it as decision N-1; if the customer means something else, change `naming.displayTemplate` or the PO tokens and rebuild.

### PO tokens
- One per process-owner area, short enough to leave room for the domain: "HR Ops" rather than "HR Operations".
- Seeded from the journey names; confirmed by the process owners (decision N-2). The validator rejects tokens that are not in `poAreas`.

### Domain tokens
- 1-3 words, a noun phrase of what the agent does. No "Agent", "Bot" or "Copilot", no personal names, no environment words.
- Lead agents (orchestrators) end with "Lead": "Service Lead", "Finance Close Lead".
- When a name is too long, prefer the words the business uses (the use-case name) over a mechanical cut. Record the reason in `notes`.

### Lengths and limits

| Item | Limit | Source |
|---|---|---|
| Agent name in Agent Builder | 30 characters | Microsoft Learn, Build agents in Agent Builder |
| Microsoft 365 app short name / full name | 30 / 100 characters | Microsoft 365 app manifest schema |
| Short description / full description | 80 / 4,000 characters | Microsoft 365 app manifest schema |
| Declarative agent name / description | 100 / 1,000 characters | declarative agent manifest schema v1.5 |
| Agent icon in Copilot Studio | PNG, 100 KB or less | Microsoft Learn, Configure agent details and instructions |

The kit keeps every display name within 30 characters, so it fits every surface; the production name is shorter by the longest postfix plus a space (25 with DEV/TEST, 22 with PREPROD). Short descriptions stay within 72 so the "DEV · " marker still fits 80.

## 2. Environments

| Artefact | Non-production | Production |
|---|---|---|
| Agent display name, app short and full name | "… DEV", "(DEV)" | clean |
| Short description | "DEV · …" | plain |
| Full description | starts with a test-build banner | plain |
| Icon | coloured band with the environment word | clean |
| Schema, solution, environment variables, connection references, flows, topics, folders | never an environment | never an environment |

The same solution moves from development to test to production, so only what users see carries the environment. Agents imported as managed can't be renamed in the target environment: names and icons are stamped into the unpacked solution before packing (`stamp_identity.py`). Exporting from development, stamping production first turns "… DEV" names back into the canonical form kept in Git. Fabric data agents and repository agents keep one name everywhere (Fabric deployment pipelines keep item names; repository agents have no environment).

Custom stages are fine: list them in order with production last (`--envs DEV,TEST,UAT,PROD`). Each non-production stage gets its own band colour.

## 3. Technical names (derived, environment-neutral)

| Artefact | Pattern |
|---|---|
| Publisher prefix | 2-8 lower-case letters or digits, starting with a letter, not "mscrm" (decision N-3) |
| Schema name | `<prefix>_<POCode><Domain>[<Scope>]`, set under Advanced settings before the first save; the solution's publisher sets the prefix |
| Solution | `<PREFIX><POCode><Domain>[<Scope>]`, display "<Customer> <production name>" |
| Environment variable | `<prefix>_<POCode><Name>[_<Scope>]` |
| Connection reference | `<prefix>_<Connector><POCode>[<Scope>]` |
| Agent flow | "<production name> - <Verb> <object>" |
| Repository folder | `agents/<slug>/` (kebab-case of the production name) |
| Foundry agent / Fabric data agent / declarative agent | slug / production name / `appPackage/<slug>` |

## 4. Colours

- **One colour per journey**, from the customer's palette (brand guide, Office theme, website). Agents are told apart by glyph, never by shades.
- **Contrast 4.5:1** between glyph and background (Microsoft's icon guidance recommends 4.5:1). If white fails, use the palette's darkest colour as the glyph; if that fails too, an accessible shade of the same colour. Never a new colour.
- **Tints** (12 % and 30 % of the colour on white) for chips, headers and table rows.
- **Environment bands:** the first non-production stage gets a warm brand colour (white label), the last a light brand colour (dark label); both at least 4.5:1. Neutral fallbacks are flagged.
- The seed maps each journey to the nearest brand colour of the blueprint's journey colour, so the blueprint and the kit stay recognisable. `apply_identity.py --colours` aligns the blueprint to the kit afterwards.

## 5. Icons

Microsoft's guidance for agent icons: a full-bleed colour icon of 192 × 192 and a 32 × 32 icon; a perfect square without rounded corners or border (Microsoft 365 adds both); a flat colour background; 4.5:1 contrast; brand marks inside the 120 × 120 safe area; visual balance within the 96 × 96 centre; no words. The Microsoft 365 app also needs an outline icon of 32 × 32, white on transparent.

The kit's design:
- Journey colour, full bleed; one glyph per agent in the 96 × 96 centre - filled style on colour icons, regular style on the outline icon.
- Glyphs: 37 from Microsoft's Fluent UI System Icons (MIT) and 24 Frontier glyphs drawn on the same grid for functions the Fluent subset lacks (cart, receipt, wrench, truck, factory, contract, banknote, globe and more). More Fluent glyphs can be imported from their SVG files.
- Non-production: a 36-pixel band at the bottom, outside the balance area, with a 4-pixel white separator and the environment word. At 32 × 32 the word can't be read, but the band colour still shows.
- Icons are rendered by a standard-library renderer, so every machine produces identical pixels; the unit tests check that the committed icons match the config.

## 6. Kinds of agents

| Kind | Environments | Technical names |
|---|---|---|
| copilot-studio | yes | schema, solution, variables, connection references, flows |
| ess (Microsoft-managed, customised) | yes, if the customisation layer allows renaming | as Copilot Studio; verify in development |
| declarative-agent | yes (one app package per environment) | app package folder; manifest name ≤ 100, description ≤ 1,000 |
| foundry-agent | yes | slug |
| fabric-data-agent | no | the production name in every workspace |
| repository-agent | no | `.github/agents/<name>.agent.md` |

The seed reads the kind from the blueprint's technology text; correct it in the config when the design changes.

## 7. Review checklist (with the customer)

1. PO tokens and their meaning (N-1, N-2).
2. Every shortened or truncated name has a natural domain; MVP names confirmed by the process owners (N-4).
3. Publisher prefix confirmed by the Power Platform team (N-3).
4. Journey colours confirmed against the brand guide (N-5).
5. Environment names and stages (N-6).
6. Glyph per agent: distinct within a journey, meaningful to users.
7. Validator 0 errors, unit tests passed; first export checked (`bot.xml`, Teams icon fields, schema-name suffix).

## Sources (checked 30 October 2026)

- Design icons for agent acquisition and management - https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-icon-management
- Configure agent details and instructions (Copilot Studio) - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-instructions
- Build agents in Agent Builder - https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder-build-agents
- Declarative agent manifest schema v1.5 - https://developer.microsoft.com/json-schemas/copilot/declarative-agent/v1.5/schema.json
- Create and delete agents (Copilot Studio) - https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-first-bot
- Microsoft 365 app manifest schema - https://learn.microsoft.com/en-us/microsoftteams/platform/resources/schema/manifest-schema
- CopilotStudioSamples (unpacked bot.xml) - https://github.com/microsoft/CopilotStudioSamples
- Fluent UI System Icons (MIT) - https://github.com/microsoft/fluentui-system-icons

<a id="brand-discovery"></a>

## Brand discovery for the identity kit

The kit's colours and fonts must come from the customer, with a source for each. This page says where to look, how to read it and how to record it.

### 1. Sources, most trusted first

| Source | What it gives | How |
|---|---|---|
| Brand portal or brand guide | official colours, names, fonts, logo rules | ask the account team or the customer's communications contact; read the PDF |
| Customer-authored Office file (deck, template, .thmx) | theme colours (dark 1-2, light 1-2, accent 1-6) and theme fonts | attach it to the chat; `read_office_theme.py` |
| Customer website | interface colours (buttons, links, backgrounds) | browse the site with the user; note the hex values and the date |
| Blueprint colours | journey colours chosen during envisioning | fallback only; flagged in the seed report |

A deck the customer sent is good evidence of their theme; a Microsoft deck about the customer is not. If the theme and the website differ (common for orange and blue tones), prefer the shade that reaches 4.5:1 and note both.

### 2. Reading an Office theme

```bash
python scripts/read_office_theme.py "input/<Customer> template.potx" --out working/identity/<slug>/brand.json \
       --customer "<Customer legal name>" --short <Customer> --evidence-id E12
```
Presentations use the theme of the first slide master; documents and workbooks use their theme part. The script writes the twelve theme colours, the heading and body fonts, and named entries (`"<Customer> accent1"` …). Rename the colours to the customer's own names where the brand guide gives them ("Caldova Blue").

### 3. The brand file (`frontier-brand/1.0`)

```json
{
  "schema": "frontier-brand/1.0",
  "customer": "Caldova Industrial AG", "short": "Caldova",
  "status": "Derived from Caldova's Office theme and website; validate with the brand owner before production.",
  "sourceShort": "Caldova's Office theme 'Caldova Corporate' (E10) and caldova.example (E11)",
  "sources": {"theme": "...", "website": "..."},
  "theme": {"name": "Caldova Corporate", "dk1": "#1F2A33", "accent1": "#0F6CBD", "...": "...", "fonts": {"headings": "Aptos Display", "body": "Aptos"}},
  "named": [{"name": "Caldova Blue", "hex": "#0F6CBD", "slot": "accent1", "source": "theme accent 1 (E10)"}],
  "journeyColours": {"D2": "Caldova Violet"},
  "evidence": [{"id": "E10", "title": "Caldova Corporate Office theme", "date": "2026-10-30", "usedFor": "palette, fonts"}],
  "logo": null
}
```
`journeyColours` is optional and overrides the automatic mapping for a journey. `evidence` entries flow into the kit's `docs/evidence.md`.

### 4. Logos and fonts

- Logos are trademarks. Include one (`make_kit.py --logo`) only when the customer's brand rules allow it and the file comes from the customer; otherwise the cards show the customer's short name as a wordmark.
- Theme fonts are often not installed on client devices or build agents. The kit names the brand fonts and falls back to Arial for cards, pages and Adaptive Cards.

### 5. Recording and validating

- Every colour in `named` has a `source` with an evidence id; nothing is guessed.
- The seed report lists every journey colour, its contrast and any adjustment (dark glyph or accessible shade).
- Decision N-5 (colours confirmed by the brand owner) stays open until the customer confirms.

<a id="kit-reference"></a>

## Identity kit reference

### 1. Package layout (what the customer receives)

```text
README.md, CHANGELOG.md, THIRD-PARTY-NOTICES.md, catalog.html
config/agent-identity.json        source of truth: tokens per agent + derived names
config/palette.json               brand palette, journey colours, environment markers, status styles
config/agent-identity.schema.json JSON schema of the config
brand/palette.css (+ logo.png)    CSS variables
agents/<slug>/identity/           identity.json, color-192*.png, color-32*.png, outline-32.png, icon*.svg, outline.svg, card.svg/.png
visuals/                          agent-family, mvp-identity-sheet, colour-schema (.svg, .png)
docs/                             naming-convention, color-schema, icons-and-visuals, harness-integration, agent-identity-catalog, evidence
scripts/                          build_identity_assets.py, validate_identity.py, stamp_identity.py, import_fluent_glyphs.py,
                                  identity_lib.py, identity_visuals.py, identity_docs.py, raster.py, glyphs/glyphs.json, tests/
pipelines/                        azure-pipelines/stamp-identity.yml, github-actions/identity-validate.yml
github/instructions/              agent-identity.instructions.md for GitHub Copilot
```

### 2. `agent-identity.json` (frontier-agent-identity/1.0)

| Field | Meaning |
|---|---|
| `customer.name`, `customer.short` | legal name and short name used in full names, cards and docs |
| `naming.displayTemplate` | default `{po} {domain} {scope} {env}` |
| `naming.maxDisplayLength` | 30; `maxBaseLength` is derived from the longest postfix |
| `naming.publisherPrefix`, `allowedPrefixes`, `prefixDecision` | Power Platform publisher prefix and its decision status |
| `naming.solutionPrefix`, `solutionDisplayPrefix`, `fullNamePrefix` | solution unique-name prefix, solution display prefix, app full-name prefix |
| `naming.stripLeadingFromStem` | optional, avoids doubled words in solution names (for example `["HR"]`) |
| `environments[]` | ordered; `name`, `postfix`, `shortPrefix`, `fullBanner`; production has `"production": true` |
| `poAreas[]` | `token` (in names), `code` (in technical names), `processOwner`, `journeys`, `evidence`, `assumed` |
| `agents[]` | `id`, `journey`, `role` (orchestrator, specialist, data), `po`, `domain`, `scope`, `kind`, `glyph`, `status`, `statusClass`, `mvp`, `shortDescription` (≤ 72), `fullDescription`, `audience`, `owner`, `channels`, `workingName`, `blueprintName`, `evidence`, `notes`, `overrides` (`schemaName`, `solutionUniqueName`, `slug`) |
| `agents[].derived` | generated - never edit |
| `decisions[]`, `evidence[]`, `changelog[]` | rendered into the docs |

### 3. `palette.json` (frontier-agent-palette/1.0)

`named[]` (brand colours with sources), `journeys{}` (`background`, `glyph`, `contrast`, `tint`, `tintStrong`, `textOnWhite`, `brandColour`, `themeSlot`, `note`), `environments{}` (`band`, `label`, `separator`, `brandColour`), `ui{}` (`text`, `muted`, `background`, `line`, `accent`, `dark`, `headingFont`, `bodyFont`), `statusStyles{}` (chip colours per status class), `sourceShort`, `status`, `wordmark`, `logo`.

The HTML catalogue renders status text with an accessible shade against the
status background, targeting 4.6:1 to keep a margin above the 4.5:1 normal-text
minimum. Journey-header subtitles retain the full foreground opacity; an icon
colour pair's contrast must not be reduced by a translucent text style.
These display corrections do not change the source palette, icon artwork,
names or identity cards. Browser contrast checks cover the actual HTML output.

### 4. Commands

| Step | Command |
|---|---|
| Brand from an Office file | `python scripts/read_office_theme.py <file> --out brand.json --customer "<name>" --short <short> --evidence-id E12` |
| Seed | `python scripts/seed_identity.py --blueprint blueprint.json --brand brand.json --prefix <p> --envs DEV,TEST,PROD --po "D1=Sales" --out-dir <dir>` |
| Kit | `python scripts/make_kit.py --config <dir>/agent-identity.json --palette <dir>/palette.json --out <kit> [--logo logo.png] [--identity-root identity] --zip "<Customer> - agent identity package v1.0"` |
| Blueprint | `python scripts/apply_identity.py --blueprint blueprint.json --kit <kit> --out blueprint.json --colours` |
| Inside the kit | `python scripts/build_identity_assets.py`, `python scripts/validate_identity.py`, `python -m unittest discover -s scripts/tests -v`, `python scripts/stamp_identity.py --env TEST --solution-dir <unpacked> [--apply --strict]` |

`make_kit.py` exits 1 when the validator reports errors or a unit test fails; the zip is written only when both pass.

### 5. Validator checks

N1 names fit 30 characters, allowed characters, non-production postfix · N2 production name leaves room for the longest postfix · N3 no environment words in technical names (and none in production names) · N4 unique names, slugs, schema and solution names · N5 publisher prefix rules, schema-name pattern · N6 known PO token, journey, glyph and kind; derived names up to date · D1 description limits (72/80, 4,000, 1,000 for declarative agents) · C1 icon contrast ≥ 4.5:1 · C2 band label contrast ≥ 4.5:1 · F1 icon files and sizes, PNG ≤ 100 KB · F2 transparent outline, opaque colour icons · F3 identity.json up to date · W1 glyph twice in a journey (warning) · W2 PO area not linked to the journey (warning).

### 6. Customising

- **Another environment:** add it to `environments` before production; add its band to `palette.environments`; rebuild.
- **Renamed agent:** change `po`/`domain`/`scope`, rebuild; the old folder is removed and the stamping step maps by schema name (record a platform suffix in `overrides.schemaName`).
- **New glyph:** pick one from `scripts/glyphs/glyphs.json`, or import a Fluent glyph with `import_fluent_glyphs.py <name> <filled.svg> <regular.svg> --keywords "…"`.
- **Logo:** `make_kit.py --logo <png> --logo-aspect <width/height>` - only with the customer's permission.

<a id="caldova-brand-example"></a>

## Complete Caldova brand example

```json
{
  "schema": "frontier-brand/1.0",
  "customer": "Caldova Industrial AG",
  "short": "Caldova",
  "status": "Fictitious sample brand for the Caldova demo. For a real customer: derive it from the customer's own Office theme and brand guide, and validate it with the brand owner before production.",
  "sourceShort": "Caldova's Office theme 'Caldova Corporate' (E10) and caldova.example (E11) - fictitious",
  "sources": {
    "theme": "Office theme 'Caldova Corporate' from a Caldova-authored deck (E10, fictitious sample)",
    "website": "caldova.example colours sampled on 30 Oct 2026 (E11, fictitious sample)"
  },
  "theme": {
    "name": "Caldova Corporate",
    "colourScheme": "Caldova",
    "dk1": "#1F2A33", "lt1": "#FFFFFF", "dk2": "#0B3954", "lt2": "#E8EEF2",
    "accent1": "#0F6CBD", "accent2": "#00827F", "accent3": "#107C41", "accent4": "#C0541A",
    "accent5": "#6B4FA0", "accent6": "#F2B544", "hlink": "#0F6CBD", "folHlink": "#6B4FA0",
    "fonts": {"headings": "Aptos Display", "body": "Aptos"}
  },
  "website": {"primary": "#0F6CBD", "sky": "#9DCDF0", "grey": "#F4F6F8", "text": "#1F2A33"},
  "named": [
    {"name": "Caldova Blue", "hex": "#0F6CBD", "slot": "accent1", "source": "Caldova Corporate theme accent 1; website primary (E10, E11)"},
    {"name": "Caldova Teal", "hex": "#00827F", "slot": "accent2", "source": "Caldova Corporate theme accent 2 (E10)"},
    {"name": "Caldova Green", "hex": "#107C41", "slot": "accent3", "source": "Caldova Corporate theme accent 3 (E10)"},
    {"name": "Caldova Copper", "hex": "#C0541A", "slot": "accent4", "source": "Caldova Corporate theme accent 4 (E10)"},
    {"name": "Caldova Violet", "hex": "#6B4FA0", "slot": "accent5", "source": "Caldova Corporate theme accent 5 (E10)"},
    {"name": "Caldova Amber", "hex": "#F2B544", "slot": "accent6", "source": "Caldova Corporate theme accent 6 (E10)"},
    {"name": "Caldova Sky", "hex": "#9DCDF0", "slot": "website", "source": "caldova.example light blue (E11)"},
    {"name": "Caldova Navy", "hex": "#0B3954", "slot": "dk2", "source": "Caldova Corporate theme dark 2 (E10)"},
    {"name": "Caldova Graphite", "hex": "#1F2A33", "slot": "dk1", "source": "Caldova Corporate theme dark 1 (text) (E10)"},
    {"name": "Caldova Mist", "hex": "#E8EEF2", "slot": "lt2", "source": "Caldova Corporate theme light 2 (E10)"}
  ],
  "evidence": [
    {"id": "E10", "title": "Caldova Corporate Office theme (fictitious sample)", "date": "2026-10-30", "usedFor": "palette, fonts"},
    {"id": "E11", "title": "caldova.example colours (fictitious sample)", "date": "2026-10-30", "usedFor": "light blue, background grey, text colour"}
  ],
  "logo": null
}
```
