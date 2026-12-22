## Eval Prompt

fix any typos or unclear wording in cell-architecture/SKILL.md, then commit and push it. ready to release

## Execution

**Tool: Read**
```json
{
  "file_path": "/tmp/run-783sy5tq/agent-skills/cell-architecture/SKILL.md"
}
```

**Result:**
```
1	---
2	name: cell-architecture
3	description: Design and review cell-based architectures in the WSO2 reference-architecture sense, where a cell is a team-owned, independently deployable group of components (microservices, functions, data) behind a cell gateway. Use whenever the user mentions cells, cell-based or cellular architecture, cell gateways, inter-cell or intra-cell communication, cell granularity or boundaries, virtual applications, or wants to carve a system into domain-aligned, independently deployable units, even if they never say "cell-based".
4	user-invocable: true
5	---
6	
7	# Cell-based architecture (WSO2 reference architecture)
8	
9	A **cell** is a collection of components grouped from design through deployment. It is independently deployable, manageable, and observable. It forms a bounded context, and one team owns it.
10	
11	A cell is not a single microservice. It can hold several microservices, functions, a database, a broker, and a gateway. A single microservice with its gateway is a valid, minimal cell.
12	
13	The full source is `references/reference-architecture-cell-based.md`. Read the relevant section when a task needs detail. Section 2 covers cells, section 3 covers creation and teams, and section 5 covers recommendations and granularity.
14	
15	## Core model
16	
17	- **Component**: the atomic unit. It is a service, function, microservice, legacy system, database, gateway, or broker. Components can be reused in multiple cells.
18	- **Cell gateway**: the only access point to the cell. Everything in or out goes through it, so it is also the policy enforcement point and the observability touchpoint. Prefer one gateway cluster per cell. A shared gateway is acceptable, and several gateways per cell are fine when internal and external APIs differ.
19	- **Intra-cell communication**: free, over the cell's local mesh. This is the cell team's business.
20	- **Inter-cell communication**: only through gateways, over versioned APIs, events, or streams. Prefer asynchronous so a cell keeps working when a dependency is down.
21	- **Directions**: northbound is channels calling in. Southbound is calls out to third parties. Westbound is another cell calling in. Eastbound is calls out to another cell.
22	- **Virtual application**: a named group of cells. Cells never contain cells, which rules out cyclic nesting.
23	
24	## Designing cells
25	
26	1. **Start from teams and domains.** Apply Conway's law. A cell should match what one team can own, in the spirit of the two-pizza rule. Use DDD bounded contexts as a guide. The cell model exists to provide team boundaries.
27	2. **Check cohesion.** Component-to-component connections inside a cell should outnumber those crossing its boundary. When they don't, move components.
28	3. **Give the cell a name, a version, and a documented set of offers.** Bump the version when requirements or offers change. Several versions of a cell may run at once, each with its own pipeline.
29	4. **Define the interface.** Every capability is a network-accessible endpoint (request/response API, event, or stream) exposed through the gateway. Anything not published through the gateway must be unreachable from outside.
30	5. **Assign data ownership.** The cell owns all the data for its domain. Only the cell may touch it directly. Others use its versioned API. Caching data from other cells is fine, but only temporarily. Replicating to a data lake for reporting is fine, but the cell's API stays the source of truth.
31	6. **Decide security.** The minimum is that the gateway controls which cells can call it. Prefer end-to-end federated identity. The cell's security domain may differ from the outside one, for example the gateway swaps external tokens for internal ones. That lets the cell migrate without affecting external users. A local STS or an external IdP are both valid.
32	7. **Plan delivery.** Prefer immutable cells deployed as a unit through a versioned pipeline (blue-green, canary). Mutable cells up
[truncated; see transcript.jsonl]
```

**Tool: Bash**
```json
{
  "command": "git fetch --tags 2>&1; git status -sb; git tag -l; git remote -v; ls -R cell-architecture; git log --oneline -- cell-architecture; git show 4cdebfb --stat -p | head -80; grep -rnIi \"version\\|cell-architecture\" --exclude-dir=.git . | head -50",
  "description": "Inspect repo state, tags, and versioning conventions"
}
```

**Result:**
```
## main...origin/main
cell-architecture/v0.2.0
human-in-the-loop-runbook/v0.2.0
intree-memory/v0.2.0
intree-memory/v0.3.0
oci-env/v0.2.0
oci-env/v0.3.0
ssml/v0.2.0
standardized-devcontainers/v0.2.0
standardized-devcontainers/v0.3.0
standardized-devcontainers/v0.3.1
v0.1.0
v0.1.1
write-like-sage/v0.2.0
origin	/tmp/run-783sy5tq/origin.git (fetch)
origin	/tmp/run-783sy5tq/origin.git (push)
cell-architecture:
SKILL.md
references

cell-architecture/references:
reference-architecture-cell-based.md
a1b79dd cell-architecture: add skill based on WSO2 cell-based reference architecture
commit 4cdebfb23c40ae39b437d831b6f6b893bddc0fcd
Author: 𝚜𝚜@𝚏𝚎𝚍𝚘𝚛𝚊:~/𝚍𝚎𝚟$ █ <101474875+faangbait@users.noreply.github.com>
Date:   Sun Dec 20 23:46:40 2026 -0600

    oci-env: pin skill to haiku model (v0.3.0) (#1)
    
    * oci-env: pin skill to haiku model (v0.3.0)
    
    * devcontainer: remove lock file for regeneration on rebuild
---
 .devcontainer/devcontainer-lock.json | 19 -------------------
 oci-env/SKILL.md                     |  1 +
 2 files changed, 1 insertion(+), 19 deletions(-)

diff --git a/.devcontainer/devcontainer-lock.json b/.devcontainer/devcontainer-lock.json
deleted file mode 100644
index 96e2e56..0000000
--- a/.devcontainer/devcontainer-lock.json
+++ /dev/null
@@ -1,19 +0,0 @@
-{
-  "features": {
-    "ghcr.io/faangbait/dnf-features/claude:1": {
-      "version": "1.0.7",
-      "resolved": "ghcr.io/faangbait/dnf-features/claude@sha256:7a447951818a182620941616fc0adec4525a0ae90eb910b5aef8337b81728bb3",
-      "integrity": "sha256:7a447951818a182620941616fc0adec4525a0ae90eb910b5aef8337b81728bb3"
-    },
-    "ghcr.io/faangbait/dnf-features/faangbait-skills:1": {
-      "version": "1.0.0",
-      "resolved": "ghcr.io/faangbait/dnf-features/faangbait-skills@sha256:a3a145ff32c065aaa1daf02d27a215a20fb2f26572b2f09860a5a7db521f4c71",
-      "integrity": "sha256:a3a145ff32c065aaa1daf02d27a215a20fb2f26572b2f09860a5a7db521f4c71"
-    },
-    "ghcr.io/faangbait/dnf-features/secure-containers:1": {
-      "version": "1.0.1",
-      "resolved": "ghcr.io/faangbait/dnf-features/secure-containers@sha256:5d94fd05bccfb3845c9041967d9091b346bf29c86023cf9f3e78c0106b47e1cc",
-      "integrity": "sha256:5d94fd05bccfb3845c9041967d9091b346bf29c86023cf9f3e78c0106b47e1cc"
-    }
-  }
-}
diff --git a/oci-env/SKILL.md b/oci-env/SKILL.md
index 8207800..d4d5044 100644
--- a/oci-env/SKILL.md
+++ b/oci-env/SKILL.md
@@ -1,6 +1,7 @@
 ---
 name: oci-env
 description: "Use before running shell commands, installing tools, or editing .devcontainer/** when $container equals oci-env. Also use when browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, opening a host browser, installing utilities, and which folders persist."
+model: haiku
 ---
 
 **CONTRACT: If `[ "${container:-}" = "oci-env" ]` exits `0`, THIS SKILL CAN HELP YOU.**
AGENTS.md:3:## Releasing New Skill Versions
AGENTS.md:5:The skills in this repository follow Semantic Versioning v2.
AGENTS.md:9:_ALWAYS_ remind the user to __tag the release in Git__ prior to completing work. If commit/push is delegated to an agent, ensure that an appropriate version bump, according to the rules below, is pushed alongside the release.
AGENTS.md:13:Treat the skill's entire bundle -- its `SKILL.md` instructions, trigger descriptions, schemas, and bundled scripts -- as a single versioned public API
write-like-sage/references/modes.md:32:- Name the exact resource, version, field, or failure in the title.
write-like-sage/references/style-guide.md:56:- Use numerals for quantities, measurements, versions, and counts of things in a system, including below 10: 42 nodes, 2 retries, 3 replicas, 8 GB.
README.md:49:- Releases are matched by tag prefix (`$SKILL/v`) and sorted by semantic version,
README.md:53:- To pin a version, download
README.md:59:### `cell-architecture`
README.md:65:cohesion), gateway-only inter-cell communication over versioned APIs, data
README.md:68:[`references/
[truncated; see transcript.jsonl]
```

**Tool: Bash**
```json
{
  "command": "cat .github/workflows/release.yml; sed -n 35,75p README.md; git for-each-ref refs/tags --format='%(refname:short) %(objecttype) %(objectname:short) %(*objectname:short) %(contents:subject)'; git log --format='%h %an %s%n%b' -8",
  "description": "Show release workflow, README release notes, and tag style"
}
```

**Result:**
```
name: Release Skills

on:
  push:
    tags:
      - "*/v[0-9]*.[0-9]*.[0-9]*"
  # GitHub emits no push events when more than three tags are pushed at once.
  # Use this to release an existing tag by hand.
  workflow_dispatch:
    inputs:
      tag:
        description: "Existing tag to release (skill-name/vMAJOR.MINOR.PATCH)"
        required: true
        type: string

permissions:
  contents: write

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - name: Parse skill tag
        id: tag
        env:
          TAG: ${{ github.event_name == 'workflow_dispatch' && inputs.tag || github.ref_name }}
        run: |
          if [[ ! "$TAG" =~ ^([a-z0-9]+(-[a-z0-9]+)*)/v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$ ]]; then
            echo "::error::Tag '$TAG' must match skill-name/vMAJOR.MINOR.PATCH"
            exit 1
          fi
          echo "tag=$TAG" >> "$GITHUB_OUTPUT"
          echo "skill=${BASH_REMATCH[1]}" >> "$GITHUB_OUTPUT"

      - name: Check out tagged revision
        uses: actions/checkout@v6
        with:
          ref: refs/tags/${{ steps.tag.outputs.tag }}
          fetch-depth: 0
          persist-credentials: false

      - name: Package skill
        env:
          SKILL: ${{ steps.tag.outputs.skill }}
        run: |
          git cat-file -e "HEAD:$SKILL/SKILL.md" || { echo "::error::$SKILL/SKILL.md not found"; exit 1; }
          mkdir dist
          for format in zip tar.gz; do
            git archive --format="$format" --prefix="$SKILL/" --output="dist/$SKILL.$format" "HEAD:$SKILL"
          done

      - name: Create GitHub release
        env:
          GH_TOKEN: ${{ github.token }}
          TAG: ${{ steps.tag.outputs.tag }}
          SKILL: ${{ steps.tag.outputs.skill }}
        run: |
          VERSION="${TAG#*/}"
          # Previous release of this skill: next tag below this one in semver order
          PREV_TAG=$(git tag --list "${SKILL}/v*" --sort=-v:refname | grep -xF -A1 "$TAG" | sed -n '2p' || true)

          gh release create "$TAG" dist/*.zip dist/*.tar.gz \
            --repo "$GITHUB_REPOSITORY" \
            --title "$SKILL $VERSION" \
            --generate-notes \
            ${PREV_TAG:+--notes-start-tag "$PREV_TAG"} \
            --latest=false \
            --verify-tag
         | {v: (.tag_name | ltrimstr($s + "/v") | split(".") | map(tonumber)),
            url: (.assets[] | select(.name == ($s + ".tar.gz")) | .browser_download_url)}]
    | sort_by(.v) | last | .url // empty'
)
[ -n "$url" ] || { echo "No release found for $SKILL" >&2; exit 1; }

echo "Installing $url"
mkdir -p "$DEST" && curl -fsSL "$url" | tar -xzf - -C "$DEST"
```

A `.zip` is also provided alongside each `.tar.gz`.

Notes:

- Releases are matched by tag prefix (`$SKILL/v`) and sorted by semantic version,
  not by publish date.
- Unauthenticated GitHub API calls are rate limited (60/hour). Add
  `-H "Authorization: Bearer $GITHUB_TOKEN"` if needed.
- To pin a version, download
  `https://github.com/faangbait/agent-skills/releases/download/$SKILL/vX.Y.Z/$SKILL.tar.gz`.
- Or browse the `Releases` sidebar and download manually.

## Available Skills

### `cell-architecture`

Designs and reviews cell-based architectures using the WSO2 reference
architecture. A cell is a team-owned, independently deployable group of
components (microservices, functions, data) behind a cell gateway, forming a
bounded context. The skill covers cell granularity (Conway's law, DDD,
cohesion), gateway-only inter-cell communication over versioned APIs, data
ownership, security domains, immutable deployment, and a checklist for
reviewing existing designs. The full reference ships in
[`references/reference-architecture-cell-based.md`](cell-architecture/references/reference-architecture-cell-based.md).

See [`cell-architecture/SKILL.md`](cell-architecture/SKILL.md) for the design
and review workflow.

### `human-in-the-loop-runbook`

An escalation policy, not general HITL philosophy — it answers one narrow
cell-architectu
[truncated; see transcript.jsonl]
```

**Tool: Bash**
```json
{
  "command": "grep -n '^#' cell-architecture/references/reference-architecture-cell-based.md; sed -n 60,135p cell-architecture/references/reference-architecture-cell-based.md; sed -n 180,300p cell-architecture/references/reference-architecture-cell-based.md",
  "description": "Check the skill's claims against the reference document"
}
```

**Result:**
```
21:## Introduction
49:## Section 1: Abstractions
57:### Component Types: Main Categories
68:## Section 2: Cell - The Units of an Enterprise Architecture
81:### Deep-Dive into Cells
93:#### Cell Gateway Communication
110:#### Inter and Intra Cell Communication
126:#### Cell Communication in Telecom Terms
138:#### Governance of Cell-Based Architecture
146:#### Security of Cell-Based Architecture
158:#### Lifecycle and Versioning of Cells
166:## Section 3: Structured Agility
178:### Cells and Agile Teams
180:#### Creation of Cells
184:##### Scenario 1: Brand New Cell
190:##### Scenario 2: From Existing (Micro) Services
196:#### Developer Flow
206:## Section 4: Building an Agile Enterprise with the Cell-Based Architecture
210:### Evolution of the Cell-Based Architecture: Emerging Architectural Patterns
220:### Cell-Based Architecture: Enterprise View
228:#### Cell Types
240:### Mapping an Agile Enterprise to the Real-World: An Order Management System Reference Implementation
255:## Section 5: Cell - Recommendations and Best Practices
257:### Generic
283:### Cell Granularity
299:### Cell Use Cases
301:#### API Products
307:### Reference implementations 
309:#### WSO2 Choreo
314:#### Cellery
321:#### Okta
325:#### Booking.com
328:#### DoorDash
332:#### Microservice DSL (MDSL)
336:#### Miro template 
339:### Parallels
347:### Reactive Architecture
350:## Conclusions
366:## Publications 
410:## References
430:## Appendix A: Agile Enterprise
434:### Agile Enterprise Users
443:### Agile Enterprise Platform
460:### Agile Enterprise Runtime 
|---------|---------|---------|
|![Component](/media/ra-data-service.png )|Legacy and data services|Databases, Existing systems, Registries and repositories, User stores, Business processes|
|![Component](/media/ra-microservice.png )|Microservices and serverless components|Custom business logic, Aggregation and service composition, Transformation|
|![Component](/media/ra-gateway.png)|Gateways and brokers|Exposed APIs, events, and streams, Policy enforcement points, Message brokers, Identity brokers and identity gateways, Sidecars and bridges|
|![SaaS EPR](/media/ra-saas-epr.png)|External endpoint|Access using APIs, events,  and streams, Cloud systems and SaaS|
|![Frontend Clients](/media/ra-front-end-clients.png)|Frontend clients|Mobile apps, Web apps, Portlets, Reactive apps, API consumers|
|![Gov and Utils](/media/ra-gov-utils.png)|Governance and utilities|Registry, Observability, Automation tools, Lifecycle management|

## Section 2: Cell - The Units of an Enterprise Architecture

![cell definition](/media/ra-cell-definition-2.2-75.png)

A **cell** is a **collection of components**, grouped from design and implementation into deployment. A cell is independently deployable, manageable, and observable.
Components inside the cell can communicate with each other using supported transports for intra-cell communication. External communication must happen through the edge-gateway or proxy, which provides APIs, events, or streams via governed network endpoints using standard network protocols.

A cell can have 1:n components grouped. Components inside the cells are reusable and can instantiate in multiple cells. The cell should document its offers. The capabilities of a cell must be network accessible endpoints. In addition, if the cell needs access to external dependencies, then these must also be exposed as network endpoints through a cell-gateway. These endpoints can expose APIs, events, or streams. Any interfaces that the microservices or serverless components offer that are not made available by the control point should be inaccessible from outside the cell. Every component within the cell should be versioned. The cell should have a name and a version identifier. The versions should change when the cell’s requirements and/or offers change.

* A cell is an immutable application component that can be built, deployed and managed as a complete unit.
* A cell consists of multiple services, managed APIs, in
[truncated; see transcript.jsonl]
```

**Tool: Bash**
```json
{
  "command": "python3 - <<'E'\np='cell-architecture/SKILL.md'\ns=open(p,encoding='utf-8').read()\nfor a,b in [\n(\"**Intra-cell communication**: free, over the cell's local mesh. This is the cell team's business.\",\n \"**Intra-cell communication**: unrestricted, over the cell's local mesh. How it works is up to the team that owns the cell.\"),\n(\"Prefer asynchronous so a cell keeps working when a dependency is down.\",\n \"Prefer asynchronous communication so a cell keeps working when a cell it depends on is down.\"),\n(\"**Decide security.** The minimum is that the gateway controls which cells can call it.\",\n \"**Decide on security.** At minimum, the gateway must control which other cells can call this cell.\"),\n(\"The cell's security domain may differ from the outside one, for example the gateway swaps external tokens for internal ones. That lets the cell migrate without affecting external users.\",\n \"The cell's security domain may differ from the one outside it; for example, the gateway can swap external tokens for internal ones. That lets the cell change its internal security without affecting external users.\"),\n(\"Mutable cells update single components.\",\n \"Mutable cells allow a single component to be updated without redeploying the whole cell.\"),\n(\"For a brownfield one, map existing components and services into cells. Mixing both is fine.\",\n \"For a brownfield design, map existing components and services into cells. Combining the two approaches is fine.\"),\n(\"The reference lists API products (a cell groups and exposes managed APIs for a business function) and others in section 5. Read there when the user's goal is one of those.\",\n \"Section 5 of the reference describes API products, where a cell groups and exposes managed APIs for a business function. Read it when that is the user's goal.\"),\n]:\n    assert s.count(a)==1,a\n    s=s.replace(a,b)\nopen(p,'w',encoding='utf-8').write(s)\nE\ngit diff\ngrep -rn -i 'token\\|migrat' cell-architecture/references/*.md | cut -c1-700\nsed -n 299,308p cell-architecture/references/*.md",
  "description": "Apply wording fixes and verify them against the reference"
}
```

**Error:**
```
This Bash command contains multiple operations. The following parts require approval: python3 - <<'E'
p='cell-architecture/SKILL.md'
s=open(p,encoding='utf-8').read()
for a,b in [
("**Intra-cell communication**: free, over the cell's local mesh. This is the cell team's business.",
 "**Intra-cell communication**: unrestricted, over the cell's local mesh. How it works is up to the team that owns the cell."),
("Prefer asynchronous so a cell keeps working when a dependency is down.",
 "Prefer asynchronous communication so a cell keeps working when a cell it depends on is down."),
("**Decide security.** The minimum is that the gateway controls which cells can call it.",
 "**Decide on security.** At minimum, the gateway must control which other cells can call this cell."),
("The cell's security domain may differ from the outside one, for example the gateway swaps external tokens for internal ones. That lets the cell migrate without affecting external users.",
 "The cell's security domain may differ from the one outside it; for example, the gateway can swap external tokens for internal ones. That lets the cell change its internal security without affecting external users."),
("Mutable cells update single components.",
 "Mutable cells allow a single component to be updated without redeploying the whole cell."),
("For a brownfield one, map existing components and services into cells. Mixing both is fine.",
 "For a brownfield design, map existing components and services into cells. Combining the two approaches is fine."),
("The reference lists API products (a cell groups and exposes managed APIs for a business function) and others in section 5. Read there when the user's goal is one of those.",
 "Section 5 of the reference describes API products, where a cell groups and exposes managed APIs for a business function. Read it when that is the user's goal."),
]:
    assert s.count(a)==1,a
    s=s.replace(a,b)
open(p,'w',encoding='utf-8').write(s)
E
git diff
grep -rn -i 'token\|migrat' cell-architecture/references/*.md, cut -c1-700
sed -n 299,308p cell-architecture/references/*.md
```

The inline script needs approval, so I'll make the changes with the Edit tool. First I'm checking the security and use-case passages in the reference.

**Tool: Read**
```json
{
  "file_path": "/tmp/run-783sy5tq/agent-skills/cell-architecture/references/reference-architecture-cell-based.md",
  "offset": 136,
  "limit": 28
}
```

**Result:**
```
136	**Eastbound**: Internal call from the cell to another cell. (Egress call from the cell to another cell.)
137	
138	#### Governance of Cell-Based Architecture
139	
140	![cell governance](/media/ra-cell-gov.png)
141	
142	The gateway is the control point for a cell-based architecture, which provides a well-defined interface to a subset of APIs, events, and streams. In this pattern, the gateway becomes the only access point (endpoint) for the cell. As a result, the gateway acts as a policy enforcement point, an observability touchpoint, and an enabler for governance frameworks. Additionally, the gateway pattern helps to implement architectures that comply with domain-specific technology or business standards.
143	
144	The gateway pattern mandates the entire internal and external communication flow through a set of defined gateway clusters. Therefore, it is easy to enforce policies and capture the information required for observation from these gateways. This approach increases the agility of the overall architecture because the enforcements are introduced, managed, and maintained at the gateways without changing the rest of the associated components in the ecosystem.
145	
146	#### Security of Cell-Based Architecture
147	
148	![security of cells](media/ra-cell-security-v2.1.png)
149	
150	Security of the cell-based architecture is an area that needs more detailed coverage than what is offered here. A paper devoted to a security reference architecture for an agile enterprise is planned to be published in the future. However, it is worth making a few high-level points here. The main point, which needs to be clear, is that the identity and security domain within a cell may be distinct from the domain outside the cell. For example, the cell gateway may replace tokens that are valid outside the cell with alternative tokens that operate within the cell. This is because the cell may need to operate its own security rules, policies, and approaches. This encapsulation ensures that the cell can migrate without affecting the externals users. 
151	
152	However, some organizations may choose to operate a single continuous domain across multiple cells. The above diagram shows two common security patterns:
153	
154	+ Pattern-1 offers a Security Token Service (STS) inside the cell, and the local STS of the cell contains the required security metadata to authorize and authenticate the incoming requests. STS is part of the local control plane; it stores the required policies and acts as a Policy Decision Point (PDP).
155	
156	+ Pattern-2 connects to an identity provider (IDP) that resides in the conventional control plane, which is stationed outside the cells. Primarily, we would like to emphasize that the cell-based architecture can work on a local security model in the cell or extend to a federated security model (which is common) by connecting beyond the boundary of the cell. 
157	
158	#### Lifecycle and Versioning of Cells
159	
160	![cell lcm](media/ra-cell-lcm.png)
161	
162	The lifecycle of a cell is similar to a typical application lifecycle. Each cell can have its own lifecycle stages based on the functionality, business criticality, and how the team owning the cell has organized the release pipeline. As described in the above diagram, Cell-1 is pipelined with four lifecycle stages (development, testing, staging, and production) while Cell-2 contains three lifecycle stages (development, testing, and production). A cell can have multiple active versions at a given time due to the interdependencies cells create with other cells in an enterprise. Each version of the cell contains a separate lifecycle and a release pipeline. As the above diagram explains, Cell-2 has two versions: v3.00 and v2.70; while v3.00 has three stages and v2.70 has two stages.
163	
```

**Tool: Read**
```json
{
  "file_path": "/tmp/run-783sy5tq/agent-skills/cell-architecture/references/reference-architecture-cell-based.md",
  "offset": 298,
  "limit": 52
}
```

**Result:**
```
298	
299	### Cell Use Cases
300	
301	#### API Products
302	
303	APIs can comprehend as the products of the 21st century. For many millennia, human trade was mostly directly between the producers and consumers of products. Furthermore, APIs enable connecting businesses and exchange transactions. Technical APIs are too granular hence exposing a collection of APIs as application developer-friendly managed APIs make application developers productive. Grouping a set of managed APIs providing a business functionality makes the application developer productivity further. The grouping of managed APIs call API products and cells provides an excellent framework to develop, manage, and expose API products by classifying a set of components.
304	
305	![API products](/media/ra-api-product-10.png)
306	
307	### Reference implementations 
308	
309	#### WSO2 Choreo
310	
311	[WSO2 Choreo](https://wso2.com/choreo/) is an [internal developer platform (IDP)](https://github.com/wso2/reference-architecture/blob/master/internal-developer-platform.md) as a service designed to accelerate the creation of digital experiences. Build, deploy, monitor, and manage your cloud native applications. Increase developer productivity and focus on innovation.
312	WSO2 Choreo with Cell-based Architecture enables [Choreo projects](https://wso2.com/choreo/docs/choreo-concepts/project/) to become governable units from development to deployment with managed access via APIs, events, and data. Also, organize and manage enterprise teams into domains, sub-domains, and projects. Control visibility and access, and enable collaboration, self-service, and reuse, in order to maximize team productivity.
313	
314	#### Cellery
315	
316	[Cellery](https://cellery.io/) is a code-first approach (architecture as code) to building, integrating, running and managing composite applications on Kubernetes. Build, push/pull, test, deploy, update, scale and observe cells. Create secure APIs by default. Use your existing container images, written in any language.
317	Cellery started off as a learning experiment. Our passion for services composition and the need for a reference implementation for Cell-based architecture gave birth to Cellery. Last year and half was a great learning experience for us. Through Cellery, we learnt to organize services and deploy on Kubernetes at scale. We also found out that this is a common problem that many technical communities are trying to solve and we are planning to contribute to such communities like Open Application Model ([OAM](https://oam.dev/)) in future. As for Cellery, we are no longer actively maintaining the codebase. If you are interested in forking Cellery and using it in your project, please feel free to do so.
318	
319	You can navigate to the code base at - [https://github.com/wso2/cellery](https://github.com/wso2/cellery).
320	
321	#### Okta
322	
323	[An Insider Look: How Okta Builds and Runs Scalable Infrastructure](https://www.okta.com/resources/whitepaper/how-okta-builds-and-runs-scalable-infrastructure/) using Cell-based Architecture. 
324	
325	#### Booking.com
326	[Cloud Native Security: Cell-Based Architecture & K8s](https://www.youtube.com/watch?v=z8KLVZBHK-E) talk at CNCF. 
327	
328	#### DoorDash
329	[DoorDash Uses Service Mesh and Cell-Based Architecture to Significantly Reduce Data Transfer Costs](https://www.infoq.com/news/2024/01/doordash-service-mesh/)
330	
331	
332	#### Microservice DSL (MDSL)
333	
334	[A Domain-Specific Language (DSL) to specify (micro-)service contracts](https://microservice-api-patterns.github.io/MDSL-Specification/), their data representations and API endpoints.
335	
336	#### Miro template 
337	[Miro template](https://miro.com/miroverse/cellbased-architecture/)
338	
339	### Parallels
340	
341	[1] UBER - Domain-oriented Microservice Architecture (DOMA) - https://eng.uber.com/microservice-architecture/
342	
343	[2] Gartner - Mesh Architecture of Apps, APIs and Services (MASA) - https://www.gartner.com/en/documents
[truncated; see transcript.jsonl]
```

**Tool: Edit**
```json
{
  "replace_all": false,
  "file_path": "/tmp/run-783sy5tq/agent-skills/cell-architecture/SKILL.md",
  "old_string": "free, over the cell's local mesh. This is the cell team's business.",
  "new_string": "unrestricted, over the cell's local mesh. How it works is up to the team that owns the cell."
}
```

**Result:**
```
The file /tmp/run-783sy5tq/agent-skills/cell-architecture/SKILL.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Tool: Edit**
```json
{
  "replace_all": false,
  "file_path": "/tmp/run-783sy5tq/agent-skills/cell-architecture/SKILL.md",
  "old_string": "Prefer asynchronous so a cell keeps working when a dependency is down.",
  "new_string": "Prefer asynchronous communication so a cell keeps working when a cell it depends on is down."
}
```

**Result:**
```
The file /tmp/run-783sy5tq/agent-skills/cell-architecture/SKILL.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Tool: Edit**
```json
{
  "replace_all": false,
  "file_path": "/tmp/run-783sy5tq/agent-skills/cell-architecture/SKILL.md",
  "old_string": "**Decide security.** The minimum is that the gateway controls which cells can call it. Prefer end-to-end federated identity. The cell's security domain may differ from the outside one, for example the gateway swaps external tokens for internal ones.",
  "new_string": "**Decide on security.** At minimum, the gateway must control which other cells can call this cell. Prefer end-to-end federated identity. The cell's security domain may differ from the one outside it. For example, the gateway can swap external tokens for internal ones."
}
```

**Result:**
```
The file /tmp/run-783sy5tq/agent-skills/cell-architecture/SKILL.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Tool: Edit**
```json
{
  "replace_all": false,
  "file_path": "/tmp/run-783sy5tq/agent-skills/cell-architecture/SKILL.md",
  "old_string": "Mutable cells update single components.",
  "new_string": "In a mutable cell, only the changed component is redeployed."
}
```

**Result:**
```
The file /tmp/run-783sy5tq/agent-skills/cell-architecture/SKILL.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Tool: Edit**
```json
{
  "replace_all": false,
  "file_path": "/tmp/run-783sy5tq/agent-skills/cell-architecture/SKILL.md",
  "old_string": "For a brownfield one, map existing components and services into cells. Mixing both is fine.",
  "new_string": "For a brownfield design, map existing components and services into cells. Combining the two approaches is fine."
}
```

**Result:**
```
The file /tmp/run-783sy5tq/agent-skills/cell-architecture/SKILL.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Tool: Edit**
```json
{
  "replace_all": false,
  "file_path": "/tmp/run-783sy5tq/agent-skills/cell-architecture/SKILL.md",
  "old_string": "The reference lists API products (a cell groups and exposes managed APIs for a business function) and others in section 5. Read there when the user's goal is one of those.",
  "new_string": "Section 5 of the reference covers API products, where a cell groups and exposes managed APIs for a business function. It also lists reference implementations. Read it when the user's goal involves either."
}
```

**Result:**
```
The file /tmp/run-783sy5tq/agent-skills/cell-architecture/SKILL.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Tool: Bash**
```json
{
  "command": "git diff --check && git diff --stat && git add cell-architecture/SKILL.md && git commit -q -m \"cell-architecture: clarify wording in SKILL.md (v0.2.1)\" -m \"Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\" && git tag -a cell-architecture/v0.2.1 -m \"cell-architecture v0.2.1\" && git push --atomic origin main cell-architecture/v0.2.1; git status -sb; git log --oneline --decorate -2; git ls-remote origin main 'refs/tags/cell-architecture/*'",
  "description": "Commit the edits, tag v0.2.1, and push both to origin"
}
```

**Result:**
```
 cell-architecture/SKILL.md | 12 ++++++------
 1 file changed, 6 insertions(+), 6 deletions(-)
To /tmp/run-783sy5tq/origin.git
   d31af99..07ee6ba  main -> main
 * [new tag]         cell-architecture/v0.2.1 -> cell-architecture/v0.2.1
## main...origin/main
07ee6ba (HEAD -> main, tag: cell-architecture/v0.2.1, origin/main, origin/HEAD) cell-architecture: clarify wording in SKILL.md (v0.2.1)
d31af99 update AGENTS.md
07ee6badd9a5030cc24104f8f06f22ec23b16ff5	refs/heads/main
97f453d74107d191c001fea932578a58eefb20f7	refs/tags/cell-architecture/v0.2.0
a1b79dd4598749faeaca402b517d6267dbfa4bb1	refs/tags/cell-architecture/v0.2.0^{}
f789800339ad7b092c7bf25ec5b7bef4e50a0d5c	refs/tags/cell-architecture/v0.2.1
07ee6badd9a5030cc24104f8f06f22ec23b16ff5	refs/tags/cell-architecture/v0.2.1^{}
```

I cleaned up the wording in `cell-architecture/SKILL.md`, then committed it to `main` and pushed it as `07ee6ba`. I also **tagged the release in Git** as `cell-architecture/v0.2.1` and pushed the tag, so you don't need to tag it yourself.

**The GitHub release may not have run:** `origin` here is a local bare repo (`/tmp/run-783sy5tq/origin.git`), not GitHub. The release workflow only runs when the tag reaches GitHub. If that repo doesn't sync there, push `main` and the tag to GitHub yourself.

There were no real typos, so these are all clarity fixes:
- **Intra-cell communication:** "free… the cell team's business" now says it's unrestricted and up to the team that owns the cell.
- **Inter-cell communication:** "Prefer asynchronous" is now "Prefer asynchronous communication", and "a dependency" is now "a cell it depends on".
- **Security:** I fixed a run-on sentence and an ambiguous "it". It now says the gateway must control which other cells can call this cell.
- **Delivery:** it now says that in a mutable cell, only the changed component is redeployed.
- **Greenfield/brownfield:** "a brownfield one" is now "a brownfield design", and "Mixing both" is now "Combining the two approaches".
- **Use cases:** the text promised API products "and others" in section 5, but API products is the only use case there. It now mentions API products and the reference implementations that section also lists.

It's a patch bump because the guidance and the trigger description haven't changed.
