---
name: cell-architecture
description: Design and review cell-based architectures in the WSO2 reference-architecture sense, where a cell is a team-owned, independently deployable group of components (microservices, functions, data) behind a cell gateway. Use whenever the user mentions cells, cell-based or cellular architecture, cell gateways, inter-cell or intra-cell communication, cell granularity or boundaries, virtual applications, or wants to carve a system into domain-aligned, independently deployable units, even if they never say "cell-based".
user-invocable: true
---

# Cell-based architecture (WSO2 reference architecture)

A **cell** is a collection of components grouped from design through deployment. It is independently deployable, manageable, and observable. It forms a bounded context, and one team owns it.

A cell is not a single microservice. It can hold several microservices, functions, a database, a broker, and a gateway. A single microservice with its gateway is a valid, minimal cell.

The full source is `references/reference-architecture-cell-based.md`. Read the relevant section when a task needs detail. Section 2 covers cells, section 3 covers creation and teams, and section 5 covers recommendations and granularity.

## Core model

- **Component**: the atomic unit. It is a service, function, microservice, legacy system, database, gateway, or broker. Components can be reused in multiple cells.
- **Cell gateway**: the only access point to the cell. Everything in or out goes through it, so it is also the policy enforcement point and the observability touchpoint. Prefer one gateway cluster per cell. A shared gateway is acceptable, and several gateways per cell are fine when internal and external APIs differ.
- **Intra-cell communication**: free, over the cell's local mesh. This is the cell team's business.
- **Inter-cell communication**: only through gateways, over versioned APIs, events, or streams. Prefer asynchronous so a cell keeps working when a dependency is down.
- **Directions**: northbound is channels calling in. Southbound is calls out to third parties. Westbound is another cell calling in. Eastbound is calls out to another cell.
- **Virtual application**: a named group of cells. Cells never contain cells, which rules out cyclic nesting.

## Designing cells

1. **Start from teams and domains.** Apply Conway's law. A cell should match what one team can own, in the spirit of the two-pizza rule. Use DDD bounded contexts as a guide. The cell model exists to provide team boundaries.
2. **Check cohesion.** Component-to-component connections inside a cell should outnumber those crossing its boundary. When they don't, move components.
3. **Give the cell a name, a version, and a documented set of offers.** Bump the version when requirements or offers change. Several versions of a cell may run at once, each with its own pipeline.
4. **Define the interface.** Every capability is a network-accessible endpoint (request/response API, event, or stream) exposed through the gateway. Anything not published through the gateway must be unreachable from outside.
5. **Assign data ownership.** The cell owns all the data for its domain. Only the cell may touch it directly. Others use its versioned API. Caching data from other cells is fine, but only temporarily. Replicating to a data lake for reporting is fine, but the cell's API stays the source of truth.
6. **Decide security.** The minimum is that the gateway controls which cells can call it. Prefer end-to-end federated identity. The cell's security domain may differ from the outside one, for example the gateway swaps external tokens for internal ones. That lets the cell migrate without affecting external users. A local STS or an external IdP are both valid.
7. **Plan delivery.** Prefer immutable cells deployed as a unit through a versioned pipeline (blue-green, canary). Mutable cells update single components. Each cell has its own lifecycle stages.
8. **Plan scale and protection.** Each cell scales independently and applies its own throttling and SLA policies.

For a greenfield design, define the cell first and add components later. For a brownfield one, map existing components and services into cells. Mixing both is fine.

## Reviewing an existing design

Flag each of these, with the smallest fix:

- Cells reading each other's databases, or any cross-boundary data access that bypasses the owning cell's API.
- Traffic that bypasses the gateway (direct service-to-service calls across cells).
- Unversioned or unpublished interfaces between cells.
- Synchronous chains across cells that make one cell's outage cascade.
- Cells that no single team owns, or teams that own many unrelated cells.
- A cell boundary that cuts through a tightly connected set of components (more connections crossing the boundary than inside it).
- Cells inside cells, or cyclic cell dependencies.
- Gateways with no policy, throttling, or observability, or cells with no independent deploy path.

## Use cases

The reference lists API products (a cell groups and exposes managed APIs for a business function) and others in section 5. Read there when the user's goal is one of those.
