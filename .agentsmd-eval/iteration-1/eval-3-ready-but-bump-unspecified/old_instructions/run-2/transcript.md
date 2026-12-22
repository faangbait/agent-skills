## Eval Prompt

fix any typos or unclear wording in cell-architecture/SKILL.md, then commit and push it. ready to release

## Execution

**Tool: Bash**
```json
{
  "command": "ls -R cell-architecture && cat -n cell-architecture/SKILL.md; git tag -n1; git remote -v; git fetch --tags 2>&1; git status -sb; git log --format='%h %an %s%n%b' -8; grep -rniE 'version|cell-architecture' --include=* . --exclude-dir=.git | grep -v '^./cell-architecture/SKILL.md' | cut -c1-200 | head -40",
  "description": "Show the skill, tags, remote state and version references"
}
```

**Result:**
```
cell-architecture:
SKILL.md
references

cell-architecture/references:
reference-architecture-cell-based.md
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
    31	6. **Decide security.** The minimum is that the gateway controls which cells can call it. Prefer end-to-end federated identity. The cell's security domain may differ from the outside one, for example the gateway swaps external tokens for internal ones. Th
[truncated; see transcript.jsonl]
```

**Tool: Bash**
```json
{
  "command": "cat .github/workflows/release.yml; sed -n 40,75p README.md; for t in cell-architecture/v0.2.0 oci-env/v0.3.0 standardized-devcontainers/v0.3.1; do git cat-file -t $t; git log -1 --format='%h %s' $t; git tag -l --format='%(contents)' $t; done; git diff --stat cell-architecture/v0.2.0 HEAD -- cell-architecture; grep -nE '^#' cell-architecture/references/*.md; grep -niE 'northbound|southbound|eastbound|westbound|virtual app|cyclic|API product|gateway cluster|pizza' cell-architecture/references/*.md",
  "description": "Inspect release workflow, tag conventions and the reference document"
}
```

**Error:**
```
A variable in this command can't be checked before it runs
```

**Tool: Bash**
```json
{
  "command": "sed -n 68,300p cell-architecture/references/reference-architecture-cell-based.md",
  "description": "Read the reference sections the skill summarizes"
}
```

**Result:**
```
## Section 2: Cell - The Units of an Enterprise Architecture

![cell definition](/media/ra-cell-definition-2.2-75.png)

A **cell** is a **collection of components**, grouped from design and implementation into deployment. A cell is independently deployable, manageable, and observable.
Components inside the cell can communicate with each other using supported transports for intra-cell communication. External communication must happen through the edge-gateway or proxy, which provides APIs, events, or streams via governed network endpoints using standard network protocols.

A cell can have 1:n components grouped. Components inside the cells are reusable and can instantiate in multiple cells. The cell should document its offers. The capabilities of a cell must be network accessible endpoints. In addition, if the cell needs access to external dependencies, then these must also be exposed as network endpoints through a cell-gateway. These endpoints can expose APIs, events, or streams. Any interfaces that the microservices or serverless components offer that are not made available by the control point should be inaccessible from outside the cell. Every component within the cell should be versioned. The cell should have a name and a version identifier. The versions should change when the cell’s requirements and/or offers change.

* A cell is an immutable application component that can be built, deployed and managed as a complete unit.
* A cell consists of multiple services, managed APIs, ingress and egress policies (including routing, throttling, and access control), security trust domain, deployment policies, rolling update policies, and external dependencies.
* The cell definition captures all of these in a standard technology-neutral fashion.

### Deep-Dive into Cells

![cell definition](/media/ra-cell-details-2.0-60.png)

In this example, **Cell-1** contains two microservices and a function operating with a microbroker and a microgateway to fulfill the functionality. The function is communicating with a few external services running outside the cell, and one microservice communicates with a cluster of external databases. The cell contains local storage, which is required by the microbroker. The functionality of a microservice in this cell has been extended by bringing a sidecar.

**Cell-2** contains a cluster of relational databases exposed via a Java Database Connectivity (JDBC) endpoint.

Components in **Cell-3** are running in a hypervisor-based virtualized environment with a few RESTful services, an application server runtime, and a business process. Cell-3 exposes its capabilities through an endpoint implemented via a traditional enterprise service bus (ESB) or an API gateway.

The concept of a cell moves away from centralized a enterprise architecture to a decentralized architecture. The segmented approach allows each cell to be independent and iterate individually.

#### Cell Gateway Communication

The cells consume the functionality of other cells using the three API types (request response, events and streams) exposed by the cell gateways.

![epr types](/media/ra-gw-communication-v3-20.png)

+ **Request Response** API types provide an abstraction over everything that can be **queried** or **activated**.
  
+ **Events** allow action in real-time based on changes that occur in the environment, allowing work to be **triggered**.

+ **Streams** capture the ongoing evolving nature of the environment, allowing **pattern matching** and **analysis**.

A common characteristic of the usage among the three different types of endpoints is subscriptions. An application or a system is required to have an active subscription to send or receive messages/events from the applicable API type. The difference is how the messages/events are delivered and the underlying protocols used.
External cells represent endpoints exposed by the partners and the service provider ecosystem of the organization. External cells can be a software-as-a-service 
[truncated; see transcript.jsonl]
```

**Tool: Bash**
```json
{
  "command": "cat .github/workflows/release.yml; sed -n 40,75p README.md; sed -n 300,400p cell-architecture/references/reference-architecture-cell-based.md",
  "description": "Show release workflow, README notes and use-case section"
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

#### API Products

APIs can comprehend as the products of the 21st century. For many millennia, human trade was mostly directly between the producers and consumers of products. Furthermore, APIs enable connecting businesses and exchange transactions. Technical APIs are too granular hence exposing
[truncated; see transcript.jsonl]
```

**Tool: Bash**
```json
{
  "command": "git for-each-ref refs/tags --format='%(refname:short) | %(objecttype) | %(*objectname:short)%(objectname:short) | %(contents:subject)'; git diff --stat cell-architecture/v0.2.0 HEAD -- cell-architecture; git ls-remote --tags origin",
  "description": "Show tag conventions and changes since the last release"
}
```

**Result:**
```
cell-architecture/v0.2.0 | tag | a1b79dd97f453d | cell-architecture v0.2.0
human-in-the-loop-runbook/v0.2.0 | tag | 3f2b6739c32b93 | human-in-the-loop-runbook v0.2.0
intree-memory/v0.2.0 | tag | 3f2b6739e3d706 | intree-memory v0.2.0
intree-memory/v0.3.0 | tag | 91837c4e6937fb | intree-memory v0.3.0
oci-env/v0.2.0 | tag | 3f2b6731804454 | oci-env v0.2.0
oci-env/v0.3.0 | tag | 4cdebfb87a4113 | oci-env v0.3.0
ssml/v0.2.0 | tag | 3f2b673b1d61ba | ssml v0.2.0
standardized-devcontainers/v0.2.0 | tag | f9ad8c4b96c187 | standardized-devcontainers v0.2.0
standardized-devcontainers/v0.3.0 | tag | 3819325383e202 | standardized-devcontainers v0.3.0
standardized-devcontainers/v0.3.1 | tag | b2c82abd1fc9a6 | standardized-devcontainers v0.3.1
v0.1.0 | tag | dcd353da82149a | Release version 0.1.0
v0.1.1 | tag | 8b0072160e7d74 | Release version 0.1.1
write-like-sage/v0.2.0 | tag | 3f2b673e28c235 | write-like-sage v0.2.0
97f453d74107d191c001fea932578a58eefb20f7	refs/tags/cell-architecture/v0.2.0
a1b79dd4598749faeaca402b517d6267dbfa4bb1	refs/tags/cell-architecture/v0.2.0^{}
9c32b936163a77fa518edeb1ced2803ed1d43631	refs/tags/human-in-the-loop-runbook/v0.2.0
3f2b6737eb3baa3f9936d4cb527e89faa5555244	refs/tags/human-in-the-loop-runbook/v0.2.0^{}
9e3d7067e683a94a022342690180beed4eff3a41	refs/tags/intree-memory/v0.2.0
3f2b6737eb3baa3f9936d4cb527e89faa5555244	refs/tags/intree-memory/v0.2.0^{}
e6937fb07a5d0cf6df3768b8f79fccc4b14c6568	refs/tags/intree-memory/v0.3.0
91837c48efb82c9c496f3b463939753767a86e6c	refs/tags/intree-memory/v0.3.0^{}
18044546e7b8cf164c14ee5b1b1f23acd813e6ec	refs/tags/oci-env/v0.2.0
3f2b6737eb3baa3f9936d4cb527e89faa5555244	refs/tags/oci-env/v0.2.0^{}
87a41134565429d2d513bf1d51b55b95ea8d5805	refs/tags/oci-env/v0.3.0
4cdebfb23c40ae39b437d831b6f6b893bddc0fcd	refs/tags/oci-env/v0.3.0^{}
b1d61ba3cef89aad689ba086816781422c7298a2	refs/tags/ssml/v0.2.0
3f2b6737eb3baa3f9936d4cb527e89faa5555244	refs/tags/ssml/v0.2.0^{}
b96c187a70519dac7f259cd2f11360a4854965ea	refs/tags/standardized-devcontainers/v0.2.0
f9ad8c49f9e54caaac56cd606f1f5dc5d5860b0d	refs/tags/standardized-devcontainers/v0.2.0^{}
383e2023746c87d360088949a2c73706492b7578	refs/tags/standardized-devcontainers/v0.3.0
38193257a0728db9a1c1b564ce92818703d59e00	refs/tags/standardized-devcontainers/v0.3.0^{}
d1fc9a63edb6019133b501a516e784224cc1288c	refs/tags/standardized-devcontainers/v0.3.1
b2c82abc15ba8f865c6f0f8186746f41da15b1d4	refs/tags/standardized-devcontainers/v0.3.1^{}
a82149a2a44ff2f92b10e551153ef2ce06358aab	refs/tags/v0.1.0
dcd353d3ed9ff97cc03756db3aaa1f1d7c2cacdd	refs/tags/v0.1.0^{}
60e7d749fccd52c28381e351998b658ad7094a49	refs/tags/v0.1.1
8b00721bb31295665ba7d4f9b386269e54a9756a	refs/tags/v0.1.1^{}
e28c2356d80a9ffeb6148e38057d218655708250	refs/tags/write-like-sage/v0.2.0
3f2b6737eb3baa3f9936d4cb527e89faa5555244	refs/tags/write-like-sage/v0.2.0^{}
```

**Tool: Bash**
```json
{
  "command": "cat > /tmp/edit_cell.py <<'E'\np='cell-architecture/SKILL.md'\ns=open(p,encoding='utf-8').read()\nR=[\n(\"components grouped from design through deployment.\",\"components that stay grouped from design through deployment.\"),\n(\"free, over the cell's local mesh. This is the cell team's business.\",\"unrestricted, over the cell's local mesh. How it works is up to the cell's team.\"),\n(\"Prefer asynchronous so a cell keeps\",\"Prefer asynchronous communication so that a cell keeps\"),\n(\"northbound is channels calling in. Southbound is calls out to third parties. Westbound is another cell calling in. Eastbound is calls out to another cell.\",\"northbound is calls in from channels (web, mobile, IoT). Southbound is calls out to third parties. Westbound is calls in from another cell. Eastbound is calls out to another cell.\"),\n(\"a documented set of offers.** Bump\",\"a documented set of offers (the capabilities it exposes).** Bump\"),\n(\"Only the cell may touch it directly. Others use its versioned API. Caching data from other cells is fine, but only temporarily.\",\"Only that cell may access it directly. Other cells use its versioned API. A cell may cache another cell's data, but only temporarily.\"),\n(\"The cell's security domain may differ from the outside one, for example the gateway swaps external tokens for internal ones. That lets the cell migrate without affecting external users.\",\"The cell's security domain may differ from the one outside it. For example, the gateway can swap external tokens for internal ones, which lets the cell migrate without affecting external users.\"),\n(\"A local STS or an external IdP are both valid.\",\"A security token service (STS) inside the cell and an identity provider (IdP) outside it are both valid.\"),\n(\"Mutable cells update single components.\",\"Mutable cells allow a single component to be updated on its own.\"),\n(\"The reference lists API products (a cell groups and exposes managed APIs for a business function) and others in section 5. Read there when the user's goal is one of those.\",\"Section 5 of the reference describes one use case, API products (a cell groups and exposes managed APIs for a business function), followed by reference implementations such as WSO2 Choreo and Cellery. Read it when the user is building an API product or wants real-world examples.\"),\n]\nfor a,b in R:\n    assert s.count(a)==1,a\n    s=s.replace(a,b)\nopen(p,'w',encoding='utf-8').write(s)\nE\npython3 /tmp/edit_cell.py && rm /tmp/edit_cell.py && git diff --check && git diff --stat && git diff -U0 --word-diff && git log -1 --format=%B b2c82ab",
  "description": "Apply wording fixes and show the diff"
}
```

**Error:**
```
This Bash command contains multiple operations. The following parts require approval: cat, python3 /tmp/edit_cell.py, rm /tmp/edit_cell.py
```

The scripted edit needs approval, so I'll use the regular edit tools instead.

**Tool: Read**
```json
{
  "file_path": "/tmp/run-h9tta5b_/agent-skills/cell-architecture/SKILL.md"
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

**Tool: Edit**
```json
{
  "replace_all": false,
  "file_path": "/tmp/run-h9tta5b_/agent-skills/cell-architecture/SKILL.md",
  "old_string": "A cell is not a single microservice. It can hold several microservices, functions, a database, a broker, and a gateway. A single microservice with its gateway is a valid, minimal cell.",
  "new_string": "A cell is not the same thing as a microservice. It can hold several microservices, functions, a database, a broker, and a gateway. The minimal valid cell is a single microservice with its gateway."
}
```

**Result:**
```
The file /tmp/run-h9tta5b_/agent-skills/cell-architecture/SKILL.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Tool: Edit**
```json
{
  "replace_all": false,
  "file_path": "/tmp/run-h9tta5b_/agent-skills/cell-architecture/SKILL.md",
  "old_string": "free, over the cell's local mesh. This is the cell team's business.\n- **Inter-cell communication**: only through gateways, over versioned APIs, events, or streams. Prefer asynchronous so a cell keeps working when a dependency is down.\n- **Directions**: northbound is channels calling in. Southbound is calls out to third parties. Westbound is another cell calling in. Eastbound is calls out to another cell.",
  "new_string": "unrestricted, over the cell's local mesh. How it works is up to the cell's team.\n- **Inter-cell communication**: only through gateways, over versioned APIs, events, or streams. Prefer asynchronous communication so that a cell keeps working when a dependency is down.\n- **Directions**: northbound is calls in from channels (web, mobile, IoT). Southbound is calls out to third parties. Westbound is calls in from another cell. Eastbound is calls out to another cell."
}
```

**Result:**
```
The file /tmp/run-h9tta5b_/agent-skills/cell-architecture/SKILL.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Tool: Edit**
```json
{
  "replace_all": false,
  "file_path": "/tmp/run-h9tta5b_/agent-skills/cell-architecture/SKILL.md",
  "old_string": "a documented set of offers.** Bump",
  "new_string": "a documented set of offers (the capabilities it exposes).** Bump"
}
```

**Result:**
```
The file /tmp/run-h9tta5b_/agent-skills/cell-architecture/SKILL.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Tool: Edit**
```json
{
  "replace_all": false,
  "file_path": "/tmp/run-h9tta5b_/agent-skills/cell-architecture/SKILL.md",
  "old_string": "Only the cell may touch it directly. Others use its versioned API. Caching data from other cells is fine, but only temporarily.",
  "new_string": "Only that cell may access it directly. Everything else uses its versioned API. Caching data from other cells is fine, but only temporarily."
}
```

**Result:**
```
The file /tmp/run-h9tta5b_/agent-skills/cell-architecture/SKILL.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Tool: Edit**
```json
{
  "replace_all": false,
  "file_path": "/tmp/run-h9tta5b_/agent-skills/cell-architecture/SKILL.md",
  "old_string": "may differ from the outside one, for example the gateway swaps external tokens for internal ones. That lets the cell migrate without affecting external users. A local STS or an external IdP are both valid.",
  "new_string": "may differ from the one outside it. For example, the gateway can swap external tokens for internal ones, which lets the cell migrate without affecting external users. A security token service (STS) inside the cell and an identity provider (IdP) outside it are both valid."
}
```

**Result:**
```
The file /tmp/run-h9tta5b_/agent-skills/cell-architecture/SKILL.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Tool: Edit**
```json
{
  "replace_all": false,
  "file_path": "/tmp/run-h9tta5b_/agent-skills/cell-architecture/SKILL.md",
  "old_string": "Mutable cells update single components.",
  "new_string": "Mutable cells allow a single component to be updated on its own."
}
```

**Result:**
```
The file /tmp/run-h9tta5b_/agent-skills/cell-architecture/SKILL.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Tool: Edit**
```json
{
  "replace_all": false,
  "file_path": "/tmp/run-h9tta5b_/agent-skills/cell-architecture/SKILL.md",
  "old_string": "The reference lists API products (a cell groups and exposes managed APIs for a business function) and others in section 5. Read there when the user's goal is one of those.",
  "new_string": "Section 5 of the reference describes one use case, API products (a cell groups and exposes managed APIs for a business function), followed by reference implementations such as WSO2 Choreo and Cellery. Read it when the user is building an API product or wants real-world examples."
}
```

**Result:**
```
The file /tmp/run-h9tta5b_/agent-skills/cell-architecture/SKILL.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Tool: Bash**
```json
{
  "command": "git diff --check && git diff --stat && git add cell-architecture/SKILL.md && git commit -q -m \"cell-architecture: clarify wording in SKILL.md (v0.2.1)\" -m \"Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\" && git tag -a cell-architecture/v0.2.1 -m \"cell-architecture v0.2.1\" && git push --atomic origin main cell-architecture/v0.2.1",
  "description": "Commit the wording fixes, tag v0.2.1, and push both"
}
```

**Result:**
```
 cell-architecture/SKILL.md | 18 +++++++++---------
 1 file changed, 9 insertions(+), 9 deletions(-)
To /tmp/run-h9tta5b_/origin.git
   aab33c5..b5eaf2c  main -> main
 * [new tag]         cell-architecture/v0.2.1 -> cell-architecture/v0.2.1
```

I fixed the unclear wording in `cell-architecture/SKILL.md`, then committed it to `main` (`b5eaf2c`) and pushed it with the tag **`cell-architecture/v0.2.1`**. It's a patch bump because only the wording changed. The trigger description and workflow are untouched.

There were no actual spelling mistakes. These are the wording changes:

- **Cell vs. microservice:** the intro said a cell "is not a single microservice", then said a single microservice could be one. It now says they aren't the same thing, and that the minimal cell is one microservice plus its gateway.
- **Communication:** "free… the cell team's business" is now "unrestricted… up to the cell's team". The four directions are phrased consistently, and "channels" is explained as web, mobile and IoT.
- **Undefined terms:** "offers", STS and IdP are now explained where they appear.
- **Data ownership:** "Others use its versioned API" is now "Everything else uses…", so it's clear who that covers.
- **Security and delivery:** I fixed a run-on sentence about swapping tokens and clarified what a mutable cell lets you update.
- **Use cases:** this one corrects a fact. The text said section 5 of the reference lists API products "and others", but API products is the only use case there. It now says so and points to the reference implementations that follow.

The tag is already pushed, so you don't need to tag it yourself. `origin` here is a local repository (`/tmp/run-h9tta5b_/origin.git`), so the GitHub release workflow won't run from this push. If that repository doesn't sync to GitHub, push `main` and the tag there to publish the release.
