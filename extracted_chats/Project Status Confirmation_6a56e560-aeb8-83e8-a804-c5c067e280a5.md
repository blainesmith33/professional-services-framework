# Project Status Confirmation

- Conversation ID: `6a56e560-aeb8-83e8-a804-c5c067e280a5`
- Exported: 2026-08-25T22:18:22.789Z
- Scope: human-visible user/assistant messages on the active conversation branch
- Raw source: matching .raw.json archive serialized from the same page-resident conversation object

---

## Assistant

The installation itself succeeded. The blocker is now isolated to the rootless storage layer, so the next step should change only the Docker storage driver, re-run the same disposable tests, and leave AzerothCore untouched.

## Assistant

{"system1_search_query":[{"q":"site:docs.docker.com rootless fuse-overlayfs storage-driver daemon.json Docker 29"},{"q":"site:docs.docker.com overlayfs case-insensitive filesystem not supported rootless Docker"},{"q":"site:github.com/moby/moby case-insensitive capable filesystem overlayfs rootless fuse-overlayfs Docker 29"},{"q":"site:github.com/containerd/containerd fuse-overlayfs snapshotter rootless Docker overlayfs case-insensitive"}],"response_length":"long"}

## Assistant

{"open":[{"ref_id":"turn155944search4"},{"ref_id":"turn155944search2"},{"ref_id":"turn723558search0"},{"ref_id":"turn155944search1"}],"response_length":"long"}

## Assistant

This is a contained, diagnosable failure—not a failed Docker installation.

Docker Engine 29 uses the **containerd image store and its overlayfs snapshotter by default**. Docker’s documentation identifies `fuse-overlayfs` as the preferred storage driver for rootless Docker when native rootless overlay is unsupported. A current Moby issue also documents Docker 29’s containerd snapshotter failing instead of falling back to `fuse-overlayfs`, which is the same failure class exposed by this SteamOS filesystem. citeturn366997view0turn366997view1turn366997view2

The corrective configuration is:

```json
{
  "features": {
    "containerd-snapshotter": false
  },
  "storage-driver": "fuse-overlayfs"
}
```

For rootless Docker, the correct daemon configuration location is `~/.config/docker/daemon.json`. Switching backends will temporarily hide the three existing images rather than destroy them, so we should preserve the old containerd data until the corrected backend passes validation. citeturn308097search0turn366997view0

RUN-0009’s containment and security validation passed; only container execution failed. fileciteturn3file0

:::writing{variant="document" id="86431"}
Continue the governed AzerothCore project by remediating the rootless Docker
storage backend and completing the Rootless Docker Functional Runtime
milestone.

This operation is authorized to change only the rootless Docker storage
configuration, restart the deck user’s Docker service, run disposable
validation workloads, and create the governed records specified below.

Do not acquire AzerothCore source, databases, modules, addons, WoW clients,
client patches, client assets, or AzerothCore container images.

The project lifecycle remains:

S0 — Proposed

===============================================================================
CURRENT VERIFIED STATE
===============================================================================

RUN-0009 and VAL-0009 established:

- Docker Engine client and server 29.6.1 are installed.
- Docker Compose v5.3.1 is installed.
- RootlessKit 3.0.1 is installed.
- The daemon is rootless and runs as UID 1000.
- The active context is rootless.
- The endpoint is unix:///run/user/1000/docker.sock.
- Docker data is under /home/deck/.local/share/docker on internal ext4.
- No rootful Docker daemon or socket exists.
- No Docker TCP API listener exists.
- SteamOS read-only mode remains enabled.
- Linger remains no.
- Three approved test images were pulled.
- No containers, test networks, test volumes, or test listeners remain.
- Containment and integrity passed.
- The functional milestone failed when the containerd overlayfs snapshotter
  attempted to start the first container.

Exact observed kernel/storage failure:

overlay: case-insensitive capable filesystem on
/home/deck/.local/share/docker/.../work not supported

The container start failed with EINVAL.

The current containerd overlayfs snapshotter did not fall back to
fuse-overlayfs.

===============================================================================
AUTHORITATIVE PATHS
===============================================================================

Authoritative governance root:

/run/media/deck/blAIneXPLAT/azerothcore/

Temporary staging root, read-only:

/run/media/deck/blAIne-476GB-SAM/blAIne/azerothcore-staging/

Existing diagnostic cache:

/home/deck/.cache/blAIne/azerothcore/RUN-0009-rootless-docker/

Authorized new diagnostic cache:

/home/deck/.cache/blAIne/azerothcore/RUN-0010-fuse-overlayfs-remediation/

Do not modify the staging root.

Do not write project records outside the authoritative governance root.

===============================================================================
AUTHORIZED INTERNAL HOST CHANGES
===============================================================================

Authorized:

- Create or modify:
  /home/deck/.config/docker/daemon.json

- Create a backup of a pre-existing daemon.json under:
  /home/deck/.cache/blAIne/azerothcore/RUN-0010-fuse-overlayfs-remediation/

- Restart:
  docker.service
  through the deck user’s systemd manager

- Pull and remove only the approved disposable images.
- Create and remove only RUN-0010 disposable containers and networks.
- Create temporary test files only inside the RUN-0010 cache.

Not authorized:

- sudo
- root shell
- root systemd changes
- enabling lingering
- disabling SteamOS read-only mode
- pacman changes
- /etc changes
- /usr changes
- /usr/local changes
- firewalld changes
- nftables or iptables policy changes
- sysctl changes
- subordinate UID/GID changes
- shell-profile changes
- Docker TCP API
- privileged containers
- host networking
- external-drive Docker data
- deleting the existing containerd image-store data
- destructive rollback of the Docker installation
- falling back automatically to vfs
- changing the RootlessKit network driver
- forcing pasta, slirp4netns, or vpnkit

===============================================================================
PRE-WRITE AND PRE-CHANGE GATES
===============================================================================

Before writing or restarting anything:

1. Verify the authoritative governance mount is read/write from the host view.
2. Reconcile any restricted namespace mount discrepancy.
3. Verify staging is a distinct filesystem.
4. Verify RUN-0009 and VAL-0009 exist.
5. Verify VAL-0009 reports:
   - containment/integrity PASS
   - functional milestone FAIL
6. Verify lifecycle remains S0 — Proposed.
7. Determine the next ADR number after ADR-0010.
8. Verify the proposed ADR, RUN-0010, and VAL-0010 filenames are absent.
9. Capture project file and metadata hashes.
10. Capture staging file and metadata hashes.
11. Capture the current bounded storage-error baseline.
12. Confirm zero new relevant storage errors.
13. Confirm Docker remains:
    - rootless
    - active as UID 1000
    - local Unix socket only
    - rootless context active
14. Confirm no rootful Docker service or socket exists.
15. Confirm no Docker TCP listener exists.
16. Confirm Linger=no.
17. Confirm SteamOS read-only mode remains enabled.
18. Confirm package, firewall, sysctl, subordinate-ID, and shell-profile state
    still match RUN-0009.
19. Confirm no containers, volumes, RUN-0009 networks, or test listeners exist.
20. Record the three retained image tags, IDs, RepoDigests, and backend state.
21. Inventory:
    /home/deck/.config/docker/
22. Determine whether daemon.json already exists.
23. If daemon.json exists:
    - Record its owner, mode, size, SHA-256, and complete keys.
    - Redact any credentials or secrets.
    - Stop if it contains a conflicting or unexplained configuration.
24. Inventory the existing containerd image-store paths and sizes without
    modifying them.
25. Confirm the Docker data root is internal ext4.
26. Verify the installed fuse-overlayfs binary:
    - exact path
    - owner and mode
    - SHA-256
    - version
    - architecture
27. Verify:
    - /dev/fuse exists
    - deck can access it
    - fusermount or fusermount3 is available where required
    - the fuse kernel module and filesystem support are visible
28. Confirm that ports 18080 and 18081 remain unused.

Stop if any mandatory gate fails.

===============================================================================
CURRENT OFFICIAL-SOURCE CONFIRMATION
===============================================================================

Using only official Docker documentation and official Moby source/issue
metadata, confirm and record:

- Docker Engine 29 uses the containerd image store by default for fresh
  installations.
- The containerd image store uses the overlayfs snapshotter by default.
- Docker supports disabling the containerd-snapshotter feature through
  daemon.json.
- Docker supports the fuse-overlayfs classic storage driver.
- Docker identifies fuse-overlayfs as the preferred rootless fallback when
  native rootless overlay cannot be used.
- Rootless daemon configuration belongs at:
  /home/deck/.config/docker/daemon.json
- Switching storage backends hides the prior backend’s images and containers
  without deleting their data.

Record source identity, retrieval timestamp, and the relevant documented
configuration fields.

Do not download new Docker executables.

===============================================================================
ARCHITECTURE DECISION
===============================================================================

Create the next sequential ADR after ADR-0010.

Expected identifier:

ADR-0011

Use the established project naming convention.

The ADR must approve:

Rootless Docker classic image storage using fuse-overlayfs.

Configuration:

{
  "features": {
    "containerd-snapshotter": false
  },
  "storage-driver": "fuse-overlayfs"
}

The ADR must state:

- The Docker Engine version remains 29.6.1.
- Docker Compose remains v5.3.1.
- RootlessKit remains unchanged.
- Docker remains rootless.
- The approved data root remains:
  /home/deck/.local/share/docker
- The approved socket remains:
  /run/user/1000/docker.sock
- The RootlessKit network and port-driver configuration remains unchanged.
- Linger remains disabled.
- No rootful daemon is introduced.
- The containerd snapshotter backend is disabled because its overlayfs
  snapshotter is incompatible with the observed case-insensitive-capable
  backing filesystem behavior.
- fuse-overlayfs is selected as the documented rootless compatibility backend.
- vfs is not selected because it is a low-performance diagnostic fallback and
  is not approved for the AzerothCore runtime.
- Existing containerd-backed image data is preserved but becomes hidden while
  the classic backend is active.
- No automatic data migration is authorized.
- Deletion of the hidden containerd backend requires a later cleanup decision.
- This ADR supersedes only the storage-backend portion of ADR-0010.
- All other ADR-0010 security, persistence, path, network, and lifecycle
  boundaries remain in force.

===============================================================================
CONFIGURATION PREPARATION
===============================================================================

Create the RUN-0010 cache with owner-only permissions.

If daemon.json does not exist:

- Record that fact.
- Prepare a new file in the RUN-0010 cache.

If daemon.json exists and is nonconflicting:

- Preserve an exact backup in the RUN-0010 cache.
- Merge only the required keys.
- Do not remove unrelated approved configuration.

Required effective configuration:

{
  "features": {
    "containerd-snapshotter": false
  },
  "storage-driver": "fuse-overlayfs"
}

Do not add a hosts key.

Do not add a TCP endpoint.

Do not add insecure registries.

Do not change the data-root unless the currently observed data-root differs
from the approved path.

Validate the prepared configuration before installation using the installed
dockerd configuration validator.

Required result:

configuration OK

Also parse the file with an independent JSON parser.

Record:

- Prepared file SHA-256
- Parsed effective configuration
- Validation command
- Validation exit status

Install the configuration atomically as:

/home/deck/.config/docker/daemon.json

Required ownership:

deck:deck

Required mode:

0600 or another owner-only mode justified by existing project convention.

===============================================================================
SERVICE RESTART AND SAFETY VALIDATION
===============================================================================

Restart only the deck user’s docker.service:

systemctl --user restart docker.service

Do not use sudo.

Wait for a bounded readiness period.

Validate:

- docker.service is loaded
- docker.service is enabled
- docker.service is active
- daemon runs as UID 1000
- RootlessKit runs as UID 1000
- active context remains rootless
- endpoint remains unix:///run/user/1000/docker.sock
- socket remains owned by deck
- no rootful daemon exists
- no rootful Docker socket exists
- no Docker TCP listener exists
- Linger remains no
- SteamOS read-only remains enabled
- firewall state remains unchanged
- package state remains unchanged
- Docker root remains:
  /home/deck/.local/share/docker
- Docker root remains on internal ext4
- storage driver reports:
  fuse-overlayfs
- containerd snapshotter integration reports disabled
- Docker no longer reports:
  driver-type io.containerd.snapshotter.v1
- Rootless security option remains present
- cgroup v2 and systemd driver remain present
- network driver remains installer-selected pasta
- port driver remains the observed implicit driver unless Docker reports a
  different unforced value

Record complete sanitized docker info and user-service logs.

If the service fails to start:

1. Preserve logs.
2. Remove only the newly installed daemon.json or restore its exact backup.
3. Restart the previously working rootless daemon configuration.
4. Confirm the old rootless daemon returns safely.
5. Stop the operation.
6. Do not run containers.
7. Do not delete Docker data.

If the daemon starts but does not report fuse-overlayfs:

- Stop further testing.
- Preserve evidence.
- Do not silently select another driver.
- Restore the prior configuration only if necessary to return the daemon to a
  known-safe rootless state.

===============================================================================
BACKEND TRANSITION VALIDATION
===============================================================================

After a successful restart:

- Record the current visible image count.
- Confirm that the three prior containerd-backed images are hidden, not
  represented as deleted.
- Record the retained hidden backend’s paths and disk usage.
- Do not manually delete or alter hidden containerd content.
- Confirm zero visible containers and volumes before testing.

Pull the same approved images into the fuse-overlayfs backend:

- hello-world:latest
- busybox:1.37.0
- alpine:3.23

Record the immutable RepoDigest for each.

Compare the new RepoDigests with RUN-0009.

Stop if the same pinned tag unexpectedly resolves to conflicting immutable
content without an explained multi-platform manifest distinction.

===============================================================================
FUNCTIONAL TESTS
===============================================================================

Use names beginning:

blaine-run0010-

Do not use privileged mode.

Do not use host network mode.

Do not mount the Docker socket, host root, /etc, /usr, /home, /run, project
drives, or host devices.

A. BASIC ENGINE TEST

Run hello-world:latest.

Required:

- Pull succeeds.
- Container is created.
- Container starts.
- Expected success output appears.
- Container exits zero.
- Container is removed.

This test directly determines whether the fuse-overlayfs remediation corrected
the RUN-0009 blocker.

If it fails:

- Stop all later tests.
- Preserve logs.
- Keep the daemon installed.
- Do not select vfs.
- Do not acquire AzerothCore.

B. DNS AND HTTPS TEST

Use alpine:3.23 without installing packages.

Validate:

- DNS resolution for registry-1.docker.io.
- TLS certificate validation.
- HTTPS connection to the registry v2 endpoint.
- Receipt of an expected HTTP response.

HTTP 401 is acceptable when DNS, TLS, certificate verification, and HTTP
transport succeed.

Do not disable certificate verification.

C. LOOPBACK-ONLY HTTP TEST

Use busybox:1.37.0.

Inside the container, generate a fixed non-sensitive index file and run the
built-in HTTP server.

Publish only:

127.0.0.1:18080:8080

Validate:

- Expected response is available through host loopback.
- Listener is bound only to 127.0.0.1.
- It is not reachable through the host LAN address.
- No firewall configuration changes.
- Container is stopped and removed.

D. RESOURCE-LIMIT TEST

Run a sleeping busybox:1.37.0 container with:

- CPU limit: 0.50 CPU
- Memory limit: 64 MiB
- PID limit: 64

Do not stress the host.

Validate through Docker inspection and readable cgroup v2 files:

- CPU limit configuration and effective cpu.max
- Memory limit configuration and effective memory.max
- PID limit configuration and effective pids.max
- Container remains running
- No OOM event
- Container is stopped and removed

Distinguish accepted configuration from observed effective cgroup values.

E. DOCKER COMPOSE TEST

Create the Compose file only inside the RUN-0010 cache.

Use:

- busybox:1.37.0
- one service
- unique project name beginning blaine-run0010
- built-in HTTP server
- loopback-only publication:
  127.0.0.1:18081:8080
- no bind mounts
- no named volumes
- no secrets
- no privileged mode
- no host network

Validate:

- docker compose config
- docker compose up
- service running
- loopback response
- expected body
- docker compose ps
- no LAN listener
- docker compose down
- project container removed
- project network removed
- no project volume exists

F. BUILD-PATH PREREQUISITE PROBE

This probe is informative and is not part of the Rootless Docker Functional
Runtime PASS criteria.

Check:

- docker buildx version
- docker build --help
- currently installed Docker CLI plugins

Do not download Buildx during this operation.

If Buildx is present, run a minimal local build using busybox:1.37.0 as the base
image and a Dockerfile stored only inside the RUN-0010 cache.

The build must:

- use no remote source other than the already approved base image
- create no privileged step
- mount no host-sensitive path
- produce a uniquely named temporary image
- run the image once
- validate its expected output
- remove the temporary image

If Buildx is absent or Docker build reports that Buildx is required, record it
as the next AzerothCore build prerequisite rather than failing the rootless
runtime milestone.

===============================================================================
CLEANUP
===============================================================================

After successful tests:

- Remove all RUN-0010 containers.
- Remove all RUN-0010 Compose resources.
- Remove all RUN-0010 networks.
- Remove all RUN-0010 volumes.
- Remove any RUN-0010 temporary build image.
- Remove newly pulled visible test images from the fuse-overlayfs backend.
- Verify ports 18080 and 18081 have no listeners.
- Verify visible container count is zero.
- Verify visible volume count is zero.
- Verify no RUN-0010 network remains.

Do not remove or alter the hidden RUN-0009 containerd-backed image data.

Retain:

- daemon.json
- rootless Docker installation
- Compose plugin
- rootless context
- docker.service
- diagnostic cache
- sanitized logs
- configuration backup, if one was needed
- test Compose file
- test Dockerfile, if created
- artifact and command manifests

===============================================================================
GOVERNANCE RECORDS
===============================================================================

Create exactly three new governance records:

1. The next sequential ADR after ADR-0010, representing:
   Rootless Docker fuse-overlayfs storage-backend remediation

2. records/executions/
   RUN-0010-remediate-rootless-docker-with-fuse-overlayfs.md

3. records/validations/
   VAL-0010-rootless-docker-fuse-overlayfs-remediation-validation.md

Do not modify prior governance records.

The ADR must include:

- Context
- RUN-0009 failure evidence
- Official-source evidence
- Decision
- Exact effective daemon configuration
- Alternatives considered
- Backend-switch consequences
- Hidden prior-backend data
- Rollback
- Deferred cleanup
- Security boundaries
- Lifecycle statement

RUN-0010 must include:

- Authorization
- Pre-change state
- fuse-overlayfs evidence
- FUSE prerequisite evidence
- Prior daemon configuration
- Configuration validation
- Exact file changes
- Service restart result
- Rootless security revalidation
- Backend transition
- Docker info
- Image digests
- Every functional test
- Build-path probe
- Cleanup
- Failed attempts and corrections
- Storage-error checks
- Remaining limitations
- Exact rollback procedure
- Confirmation that no AzerothCore or client content was acquired
- Lifecycle statement

VAL-0010 must independently verify:

- Exactly three governance files were created.
- No prior governance file changed.
- Staging remained unchanged.
- daemon.json contains only the approved effective configuration and any
  explicitly preserved nonconflicting keys.
- daemon.json is valid JSON.
- dockerd accepts the configuration.
- Docker Engine remains 29.6.1.
- Docker Compose remains v5.3.1.
- RootlessKit remains 3.0.1.
- Docker remains rootless.
- Active context remains rootless.
- Endpoint remains the approved Unix socket.
- No Docker TCP listener exists.
- No rootful daemon or socket exists.
- Data root remains approved internal ext4.
- Storage driver is fuse-overlayfs.
- containerd snapshotter image storage is disabled.
- Hidden old-backend data was not deleted.
- Basic container test passed.
- DNS and HTTPS test passed.
- Loopback-only test passed.
- Resource-limit test passed.
- Compose test passed.
- Build-path probe result is accurately classified.
- No test containers remain.
- No test networks remain.
- No test volumes remain.
- No visible test images remain.
- No listener remains on 18080 or 18081.
- Linger remains no.
- SteamOS read-only mode remains enabled.
- Package database remains unchanged.
- Firewall remains unchanged.
- Sysctl and subordinate-ID state remain unchanged.
- Shell profiles remain unchanged.
- No unauthorized host path changed.
- No new relevant storage errors occurred.
- No AzerothCore source, database, module, addon, client, client modification,
  credential, or proprietary game asset was acquired.
- Lifecycle remains S0 — Proposed.

Validation must report separate results for:

- Configuration
- Service startup
- Rootless containment
- Storage backend
- Basic container
- DNS/HTTPS
- Loopback publication
- Resource limits
- Compose
- Cleanup
- Governance integrity
- Storage reliability
- Overall functional milestone

===============================================================================
STOP CONDITIONS
===============================================================================

Stop before changing daemon.json if:

- fuse-overlayfs is absent or invalid.
- /dev/fuse is unavailable to deck.
- The current daemon configuration contains unresolved conflicts.
- The old backend cannot be inventoried safely.
- A new storage error appears.
- The authoritative mount becomes read-only.
- Rootless security has regressed.
- A target governance filename exists.

Stop after restart if:

- docker.service does not become healthy.
- Docker is not rootless.
- Storage driver is not fuse-overlayfs.
- containerd snapshotter remains active for image storage.
- Data root changes.
- A rootful daemon or socket appears.
- A Docker TCP listener appears.
- Socket ownership becomes unsafe.
- Firewall or SteamOS state changes.
- A new storage error appears.

Stop after the basic container test if it fails.

Do not automatically select:

- vfs
- overlay2
- btrfs
- zfs
- another data root
- another Docker version

===============================================================================
FINAL RESPONSE
===============================================================================

Report:

- Whether ADR-0011 was created
- Whether daemon.json was created or merged
- Effective daemon configuration
- fuse-overlayfs version
- Docker service state
- Docker Engine version
- Compose version
- RootlessKit version
- Active context
- Endpoint
- Data root
- Storage driver
- Containerd snapshotter state
- Network driver
- Port driver
- Basic test result
- DNS/HTTPS result
- Loopback result
- Resource-limit result
- Compose result
- Buildx/build-path probe result
- Cleanup result
- Hidden prior-backend data size and status
- Governance files created
- Validation result
- New storage-error count
- Confirmation that no AzerothCore or client content was acquired
- Confirmation that lifecycle remains S0 — Proposed

Do not begin AzerothCore acquisition after this operation.
:::

Run this through Codex next. After it passes, the next governed step should formalize the realm-specific client-directory and compatibility architecture before acquiring AzerothCore.

## User

the other thing we need to do is download chromiecraft

## Assistant

I’m separating two possibilities before we add it to the plan: the ChromieCraft server source/build environment versus the ChromieCraft-compatible game client. They are different acquisition tracks and need different governance.

## Assistant

{"system1_search_query":[{"q":"official ChromieCraft GitHub server source download AzerothCore"},{"q":"official ChromieCraft website download client"},{"q":"site:github.com/azerothcore ChromieCraft repository official"},{"q":"site:chromiecraft.com download client"}],"response_length":"long"}

## Assistant

Yes. We should add the **ChromieCraft client** as a separate acquisition task.

ChromieCraft’s official download is a clean WoW **3.3.5a client with the ChromieCraft realmlist already configured**. ChromieCraft also now publishes custom client changes, including `patch-Z.mpq` and an all-in-one patch package, so the client directory needs to preserve both the base client and the exact ChromieCraft patch state. citeturn550243search1turn550243search2turn550243search12

I would classify it separately from our own realm clients:

```text
azerothcore/windows/clients/
├── base/
│   └── CLT-BASE-335A-001/
├── project-realms/
│   ├── CLT-REALM-001/
│   └── CLT-REALM-002/
└── external-realms/
    └── CLT-CHROMIECRAFT-001/
        ├── client/
        ├── patches/
        ├── addons/
        ├── source-evidence/
        └── manifest/
```

`CLT-CHROMIECRAFT-001` should record:

- Official download source
- Retrieval date
- Archive filename and size
- SHA-256 checksums
- WoW client version and build
- Configured realmlist
- Exact ChromieCraft patch files
- Patch installation order
- Addon profile
- Validation that it launches and connects
- Whether it remains clean or has been modified since acquisition

This is primarily an **external-server client profile**, not one of our locally hosted realm deployments. ChromieCraft itself is powered by AzerothCore; its public AzerothCore fork is read-only and directs development back to the main AzerothCore repository. citeturn550243search3turn550243search5

The corrected order is now:

1. Finish the Docker `fuse-overlayfs` remediation.
2. Formalize the server/client compatibility and client-directory architecture.
3. Download and preserve the official ChromieCraft client and current ChromieCraft patches.
4. Validate the client locally.
5. Then acquire the official AzerothCore source and build our clean baseline.

The ChromieCraft client should remain local and excluded from Git or distributable project artifacts because it contains proprietary game assets.

## User

that is still running, but I was thinking, we should probably grab all the official WoW documentation we can to help with this project.

## Assistant

That should be a governed documentation acquisition track, not an ad hoc download folder. I’m checking what Blizzard still publishes officially and where historical 3.3.5a material is incomplete.

## Assistant

{"system1_search_query":[{"q":"site:blizzard.com World of Warcraft manual PDF official Wrath of the Lich King"},{"q":"site:us.battle.net/support World of Warcraft addons policy official"},{"q":"site:develop.battle.net World of Warcraft API documentation official"},{"q":"site:github.com/BlizzardInterfaceCode World of Warcraft interface source official"}],"response_length":"long"}

## Assistant

{"system1_search_query":[{"q":"site:us.forums.blizzard.com/en/wow \"exportInterfaceFiles code\" Blizzard"},{"q":"site:us.forums.blizzard.com/en/wow \"FrameXML\" \"exportInterfaceFiles\""},{"q":"site:blizzard.com \"World of Warcraft\" \"API Terms of Use\""},{"q":"site:develop.battle.net/legal api terms use Blizzard developer"}],"response_length":"medium"}

## Assistant

Yes. This should become a **governed WoW documentation corpus**, not a loose folder of saved web pages.

The most important distinction is that Blizzard still hosts useful official material, but there is no complete Blizzard-published technical specification for the original 3.3.5a client, server protocol, database schema, DBC formats, or addon API. The official corpus will therefore be authoritative where it applies, but it will not eliminate the need for AzerothCore documentation, exact client inspection, and carefully labeled community research.

## Documentation source classes

### 1. Historical Blizzard documentation

Preserve the official Blizzard-hosted manuals for:

- Original World of Warcraft
- The Burning Crusade
- Wrath of the Lich King

Blizzard still hosts the original English-language manuals on its media infrastructure, including the official Wrath manual. citeturn201831search8turn265603search1turn265603search4

These are useful for:

- Original terminology
- Gameplay-system descriptions
- Installation-era assumptions
- Interface explanations
- Classes, professions, races, and world concepts
- Historical copyright and attribution evidence

They are not sufficient technical documentation for emulator development.

### 2. Blizzard policy and legal material

We should preserve dated snapshots of:

- Current Blizzard EULA
- Blizzard Developer API Terms of Use
- WoW UI Add-On Development Policy
- Relevant copyright and media policies
- Any official rules concerning addons, modified assets, music, distribution, automation, and API use

The Blizzard EULA states that use is licensed rather than sold and governs installation and use of the platform and games. Blizzard separately publishes Developer API terms, and its UI Add-On Development Policy requires visible addon code, free distribution, and compliance with Blizzard’s terms. citeturn265603search2turn350626search2turn584769search0

This material should have an **effective-date field**, because legal and policy pages can change independently of our project.

### 3. Blizzard Developer Portal documentation

Archive the current official:

- World of Warcraft Game Data APIs
- Profile APIs
- OAuth documentation
- Namespace and regional behavior
- API terms and rate-limit information
- Schema examples and endpoint metadata

Blizzard maintains current World of Warcraft Game Data API documentation through its developer portal. citeturn201831search1

However, this corpus must be labeled:

> Current Battle.net web API reference—not an authoritative 3.3.5a client, addon, packet, or AzerothCore specification.

It may still help later with account-independent data lookup, external tooling, dashboards, and Realm Control integrations.

### 4. Exact-client primary-source interface material

For each governed client, we should preserve the interface code extracted from that **exact client build**, where the client supports it:

- `FrameXML`
- `SharedXML`
- Blizzard-provided addons
- UI XML
- Lua implementation
- TOC metadata
- Client interface number
- Extracted artwork manifest, where relevant
- Console-command evidence
- Checksums

Blizzard’s forum documentation records the `ExportInterfaceFiles code` mechanism for extracting Blizzard’s interface implementation from a client installation. citeturn350626search0turn350626search3

For this project, exact-client extraction is more valuable than a current online UI mirror because we need to know what **our specific 3.3.5a client actually implements**.

Each extraction should be bound to a client identifier:

```text
CLT-BASE-335A-001
CLT-CHROMIECRAFT-001
CLT-REALM-001
```

This lets us identify API differences introduced by custom patches or client modifications.

## Proposed directory structure

```text
azerothcore/documentation/source-corpus/
├── blizzard/
│   ├── historical-manuals/
│   │   ├── classic/
│   │   ├── burning-crusade/
│   │   └── wrath-of-the-lich-king/
│   ├── legal-and-policy/
│   │   ├── eula/
│   │   ├── developer-api-terms/
│   │   └── addon-development-policy/
│   ├── developer-portal/
│   │   ├── game-data-api/
│   │   ├── profile-api/
│   │   └── authentication/
│   ├── official-support/
│   ├── official-blue-posts/
│   └── official-patch-material/
├── client-primary-sources/
│   ├── CLT-BASE-335A-001/
│   ├── CLT-CHROMIECRAFT-001/
│   └── realm-client-variants/
├── azerothcore/
├── chromiecraft/
├── source-manifests/
└── indexes/
```

## Provenance rules

Every acquired item should record:

- Source organization
- Official or nonofficial status
- Author or publisher
- Original URL
- Final retrieval URL
- Retrieval timestamp
- Publication or effective date
- Title
- Document type
- Language
- File size
- SHA-256
- MIME type
- Relevant game version
- Current versus historical classification
- Copyright or license notice
- Whether redistribution is permitted
- Whether it may be committed to Git
- Superseded-by relationship
- Notes about technical applicability

The manifest should distinguish:

- **Official Blizzard-authored**
- **Official Blizzard-distributed**
- **Blizzard-hosted community material**
- **Client-extracted primary source**
- **Official AzerothCore**
- **Official ChromieCraft**
- **Third-party/community secondary source**

A Blizzard forum post is not automatically Blizzard-authored merely because Blizzard hosts it.

## Where this fits in the sequence

After the current Docker remediation completes:

1. Review and close the Docker result.
2. Formalize the realm/client compatibility architecture.
3. Formalize the documentation-corpus architecture.
4. Acquire the official Blizzard documentation corpus.
5. Acquire and inventory the ChromieCraft client.
6. Extract and checksum its available client-interface source.
7. Acquire AzerothCore and establish the clean server baseline.

The documentation operation should archive publicly available official documents and metadata, but it should not crawl authenticated Battle.net areas, download game assets under the label of “documentation,” or place Blizzard-owned material in a public Git repository.

## User

maybe after codex finishes, this is the right time for a hand off

## Assistant

Yes. After Codex finishes the `fuse-overlayfs` remediation, that is the correct handoff point.

The handoff should capture:

- Current Docker installation and whether the functional milestone passed
- Exact storage-backend decision and remaining Docker limitations
- Authoritative paths, lifecycle, records, and storage warnings
- Clean AzerothCore baseline sequence
- Multi-realm and full-stack feature architecture
- Realm-specific client variants and server/client compatibility manifests
- ChromieCraft client acquisition and validation
- Governed Blizzard/WoW documentation corpus
- What physically exists versus what is only planned
- Exact next recommended Codex operation

We should wait for the current result so the handoff contains the verified Docker state rather than an unresolved in-progress operation.

## Assistant

The remediation succeeded technically: containers, DNS/HTTPS, resource limits, and Compose all work. The remaining failure is a strict network-boundary assertion, not a broken Docker runtime. I’m consolidating the verified state and deferred client/documentation work into the new-chat handoff.

## Assistant

The Docker remediation succeeded. Containers now run correctly under `fuse-overlayfs`; the remaining failure is limited to the strict network-listener assertion. Docker requested and reported loopback-only publication, same-host access through the LAN address failed, but `pasta` represented its forwarding socket as `0.0.0.0`. An independent device on the LAN has not yet tested that port. Buildx is also still absent. fileciteturn4file0

Use the following as the first message in the new chat.

:::writing{variant="document" id="41862"}
# AZEROTHCORE PROJECT HANDOFF

**Date:** July 14, 2026  
**User:** Blaine Smith  
**Project lifecycle:** `S0 — Proposed`

## 1. Working method

Blaine directs the project through ChatGPT and executes exact governed prompts through Codex.

Operating rules:

- Proceed one bounded step at a time.
- Review each Codex result before authorizing the next operation.
- Do not claim that something exists, works, or has been validated without evidence.
- Preserve failures, corrections, warnings, and validation evidence.
- Do not begin downloads, installations, source acquisition, or implementation automatically.
- When execution is required, provide one exact, copyable Codex prompt.
- The lifecycle remains `S0 — Proposed` unless Blaine explicitly approves advancement.

---

## 2. Project identity

This is an AzerothCore development project beneath the broader blAIne umbrella.

Conceptual structure:

```text
blAIne
└── AzerothCore development project
    ├── Multi-realm server environment
    ├── Clean AzerothCore baseline
    ├── Research and development realms
    ├── Server modules
    ├── Client addons
    ├── Realm-specific client variants
    ├── Full-stack feature packages
    ├── WoW documentation corpus
    └── blAIne Realm Control
```

The provisional control-plane name remains:

**blAIne Realm Control**

It is a subordinate project component, not the definition of blAIne as a whole.

---

## 3. Authoritative paths

### Governance and project root

```text
/run/media/deck/blAIneXPLAT/azerothcore/
```

### Linux project area

```text
/run/media/deck/blAIneXPLAT/azerothcore/linux/
```

### Reserved Windows and client area

```text
/run/media/deck/blAIneXPLAT/azerothcore/windows/
```

### Temporary staging parent

```text
/run/media/deck/blAIne-476GB-SAM/blAIne/
```

### Temporary AzerothCore staging root

```text
/run/media/deck/blAIne-476GB-SAM/blAIne/azerothcore-staging/
```

Do not write outside authorized roots without explicit approval.

The temporary staging drive has a documented history of USB/UAS disconnects, device-offline events, I/O errors, journal errors, and cache-sync failures. No new relevant errors appeared during the latest operations, but the historical reliability problem remains unresolved.

The staging drive must not contain the only copy of unique work.

---

## 4. Current physical state

The project has governance records, architecture decisions, manifests, templates, and staging scaffolding.

The staging structure remains:

- 121 directories
- 147 files
- Content SHA-256:
  `3cbf32be8fad7025854b22af89a127cd5443d0b369bd8faa7f5ad1f0d549be9f`

The project itself is not currently a Git repository.

No AzerothCore source, databases, modules, addons, WoW client, ChromieCraft client, client patches, credentials, or AzerothCore container images have been acquired.

---

## 5. Docker installation state

Rootless Docker is now installed and operational for ordinary container execution.

### Installed versions

- Docker client: `29.6.1`
- Docker server: `29.6.1`
- Docker Compose: `v5.3.1`
- RootlessKit: `3.0.1`
- containerd: `2.2.5`
- runc: `1.3.6`
- fuse-overlayfs: `1.15`

### Runtime identity

- User: `deck`
- UID: `1000`
- Active Docker context: `rootless`
- Docker endpoint:

```text
unix:///run/user/1000/docker.sock
```

- Docker data root:

```text
/home/deck/.local/share/docker
```

- Backing storage: internal `/dev/nvme0n1p8`
- Filesystem: ext4, read/write
- Rootless network driver: `pasta`
- Rootless port driver: `implicit`
- Cgroup version: v2
- Cgroup driver: systemd
- User service: enabled and active
- Linger: `no`
- SteamOS read-only mode: enabled

No rootful Docker daemon or rootful Docker socket exists.

No Docker TCP API listener exists.

No firewall, package database, sysctl, subordinate-ID, shell-profile, SteamOS immutability, or root-system service changes were made.

---

## 6. Docker storage remediation

The first Docker functional attempt failed because Docker Engine 29’s containerd overlayfs snapshotter could not operate on the SteamOS internal home filesystem.

Observed failure:

```text
overlay: case-insensitive capable filesystem ... not supported
```

The storage backend was governed through:

```text
ADR-0011-rootless-docker-fuse-overlayfs-storage-backend-remediation.md
```

The installed rootless daemon configuration is:

```json
{
  "features": {
    "containerd-snapshotter": false
  },
  "storage-driver": "fuse-overlayfs"
}
```

Configuration path:

```text
/home/deck/.config/docker/daemon.json
```

Ownership and mode:

```text
deck:deck
0600
```

Docker now reports:

- Storage driver: `fuse-overlayfs`
- Containerd snapshotter image storage: disabled
- Rootless security: active
- Approved internal data root: unchanged

The prior containerd-backed image store was preserved rather than deleted.

Hidden prior backend state:

- Size: 19,357,601 bytes
- Files: 531
- All three RUN-0009 image digest blobs remain present

Cleanup or migration of that hidden backend is deferred.

---

## 7. Docker functional results

### Passed

- Rootless daemon startup
- Rootless security containment
- `hello-world` container execution
- DNS resolution inside a container
- TLS and HTTPS transport to Docker Registry
- CPU quota enforcement
- Memory-limit enforcement
- PID-limit enforcement
- Docker Compose configuration
- Docker Compose startup
- Docker Compose service execution
- Docker Compose teardown
- Test-resource cleanup

Observed resource limits:

```text
cpu.max=50000 100000
memory.max=67108864
pids.max=64
```

No OOM event occurred.

Final cleanup state:

- Containers: 0
- Visible images: 0
- Volumes: 0
- RUN-0010 networks: 0
- Non-default networks: 0
- Listeners on 18080: 0
- Listeners on 18081: 0

### Unresolved network-boundary result

Docker was instructed to publish:

```text
127.0.0.1:18080
127.0.0.1:18081
```

Docker’s binding metadata reported the requested loopback addresses.

Host loopback access succeeded.

Access through the host’s own LAN address failed.

However, while the publication was active, `pasta` represented the UID-1000 forwarding socket as:

```text
0.0.0.0:18080
0.0.0.0:18081
```

Therefore:

- Effective same-host loopback behavior: passed
- Same-host LAN-address connection attempt: failed as intended
- Literal kernel socket bound only to `127.0.0.1`: failed
- Independent remote-LAN-device non-exposure test: not performed
- Overall Rootless Docker Functional Runtime milestone: remains formally `FAIL`

This is not a container-execution failure. It is an unresolved network-boundary validation issue.

Do not expose AzerothCore ports to the LAN until this is resolved or explicitly accepted through an ADR.

---

## 8. Missing Docker build prerequisite

Docker Buildx is absent.

Observed:

```text
docker buildx version
```

Result:

```text
unknown command: docker buildx
```

The legacy `docker build` interface exists but warns that the legacy builder is deprecated.

Buildx is the next required Docker build prerequisite before attempting the main AzerothCore Compose/source workflow.

No Buildx download or installation has occurred.

---

## 9. Latest governed records

### Docker prerequisite audit

```text
records/audits/
AUD-0003-steamos-rootless-docker-prerequisite-audit.md
```

### Runtime architecture

```text
records/decisions/
ADR-0010-rootless-docker-runtime-persistence-storage-and-network-architecture.md
```

### Initial Docker installation

```text
records/executions/
RUN-0009-install-and-validate-rootless-docker-functional-runtime.md

records/validations/
VAL-0009-rootless-docker-functional-runtime-validation.md
```

### Storage remediation

```text
records/decisions/
ADR-0011-rootless-docker-fuse-overlayfs-storage-backend-remediation.md

records/executions/
RUN-0010-remediate-rootless-docker-with-fuse-overlayfs.md

records/validations/
VAL-0010-rootless-docker-fuse-overlayfs-remediation-validation.md
```

Latest validation conclusions:

- Storage remediation: PASS
- Rootless containment: PASS
- Container execution: PASS
- DNS/HTTPS: PASS
- Resource limits: PASS
- Compose orchestration: PASS
- Cleanup: PASS
- Strict loopback listener-shape assertion: FAIL
- Overall functional milestone: formally FAIL
- New relevant storage errors: 0
- Lifecycle: `S0 — Proposed`

---

## 10. Multi-realm architecture

The project is intended to support multiple AzerothCore realms.

Each worldserver must remain independently identifiable and isolatable with separate:

- Realm ID
- Realm name
- Network port
- Configuration
- World database
- Characters database
- Module manifest
- Server build record
- Backup set
- Logs
- Validation records
- Required client identifier
- Required addon profile
- Required protocol version

Planned instance classes:

- Baseline
- Research
- Development
- Integrated
- Disposable

Initial planned identifiers include:

```text
SRV-BASELINE-001
SRV-RESEARCH-001
SRV-INTEGRATED-001
```

These are planned identifiers only. No AzerothCore servers currently exist.

---

## 11. Clean-baseline-first sequence

The first operational AzerothCore environment must be:

- Clean
- Unmodded
- WotLK 3.3.5a
- Built from an exact pinned AzerothCore commit
- Free of custom modules
- Free of custom core changes
- Free of custom client modifications

The clean baseline will establish:

- Runtime functionality
- Build reproducibility
- Database initialization
- Authserver operation
- Worldserver operation
- Local network behavior
- Client connection
- Performance baseline
- Comparison point for later modifications

Do not begin module acquisition before the baseline unless Blaine explicitly changes the order.

---

## 12. Server and client compatibility architecture

A realm may require a specific client variant, not merely a different addon folder.

Each realm deployment must eventually bind together:

- Exact AzerothCore core commit
- Server-module set and commits
- Database revision
- Required client baseline
- Client patches or MPQ files
- Modified DBC or data files
- Client executable modifications
- Required addon profile
- Client/server protocol version
- Realm Control definitions
- Presets
- Validation evidence

Compatibility must distinguish:

- Connection-compatible
- Feature-compatible
- Protocol-compatible
- Asset-compatible
- Fully validated

Proposed client structure:

```text
azerothcore/windows/clients/
├── base/
│   └── CLT-BASE-335A-001/
├── project-realms/
│   ├── CLT-REALM-001/
│   ├── CLT-REALM-002/
│   └── CLT-REALM-003/
├── external-realms/
│   └── CLT-CHROMIECRAFT-001/
└── disposable/
```

Supporting directories should include:

```text
patches/
addons/
launch-profiles/
manifests/
compatibility/
validation/
source-evidence/
```

A protected, verified base 3.3.5a client should be preserved. Derived clients may eventually use copies, reflinks, overlays, or generated patch profiles, but no storage method has yet been selected.

Do not assume that every realm can share one client installation.

Client assets must not be committed to public Git or treated as distributable project artifacts.

---

## 13. ChromieCraft acquisition

Blaine wants the official ChromieCraft-compatible client downloaded.

Planned identifier:

```text
CLT-CHROMIECRAFT-001
```

It should be treated as an external-realm client profile rather than one of the locally hosted project realms.

The acquisition must record:

- Official source
- Final download source
- Retrieval timestamp
- Archive filename
- File size
- SHA-256
- Client version and build
- Realmlist configuration
- ChromieCraft patch files
- Patch order
- Addon profile
- Launch result
- Connection result
- Any modification after acquisition

No ChromieCraft client or patches have been downloaded yet.

---

## 14. WoW documentation corpus

Blaine wants to acquire as much official World of Warcraft documentation as practical to support the project.

This should be a governed documentation corpus, not an unstructured download folder.

Proposed structure:

```text
azerothcore/documentation/source-corpus/
├── blizzard/
│   ├── historical-manuals/
│   │   ├── classic/
│   │   ├── burning-crusade/
│   │   └── wrath-of-the-lich-king/
│   ├── legal-and-policy/
│   ├── developer-portal/
│   ├── official-support/
│   ├── official-blue-posts/
│   └── official-patch-material/
├── client-primary-sources/
│   ├── CLT-BASE-335A-001/
│   ├── CLT-CHROMIECRAFT-001/
│   └── realm-client-variants/
├── azerothcore/
├── chromiecraft/
├── source-manifests/
└── indexes/
```

Documentation classes should include:

- Historical Blizzard game manuals
- Blizzard EULA and policy material
- WoW addon-development policy
- Blizzard Developer API documentation
- Authentication and namespace documentation
- Official support articles
- Official patch information
- Official Blizzard-authored forum posts where relevant
- Exact-client extracted FrameXML, SharedXML, Blizzard addons, XML, Lua, and TOC metadata
- Official AzerothCore documentation
- Official ChromieCraft documentation

Each acquired item should record:

- Publisher
- Official/nonofficial classification
- Author
- Original URL
- Final retrieval URL
- Retrieval timestamp
- Publication or effective date
- Title
- Document type
- Language
- File size
- SHA-256
- MIME type
- Relevant game/client version
- Current or historical classification
- Copyright or license notice
- Redistribution status
- Git eligibility
- Superseded-by relationship
- Technical applicability

No documentation corpus has yet been acquired.

---

## 15. blAIne Realm Control

blAIne Realm Control remains a planned local-first command-and-control layer.

Initial maturity stage:

```text
RC-S1 — Read-only observatory
```

Planned capabilities include:

- Realm health
- Authserver health
- Worldserver health
- Database health
- Container health
- Logs
- Player count
- Uptime
- Build state
- Core and module commits
- Client compatibility requirements
- Backup state
- Resource use
- Realm commands
- Governed presets
- Structured database operations
- Later command execution through a broker

It must not expose the Docker socket directly to a browser.

It must not provide unrestricted host root access.

Nothing operational has been implemented yet.

---

## 16. Full-stack feature packages

An eventual gameplay feature may contain:

```text
Feature package
├── Server module
├── Optional client addon
├── Optional client patch
├── Realm Control integration
├── Protocol contract
├── Database migrations
├── Configuration
├── Presets
├── Documentation
└── Tests
```

The server remains authoritative for protected gameplay state.

Client and addon messages must be treated as untrusted requests and validated by the server.

No feature package has been implemented.

---

## 17. Recommended next sequence

Do not begin AzerothCore acquisition immediately.

Recommended sequence:

1. Resolve the Docker port-publication boundary.
   - Prefer one governed test from an independent device on the same LAN while Docker requests a `127.0.0.1` publication.
   - If the independent device cannot connect, decide through an ADR whether the `pasta` wildcard socket representation is acceptable for local-development use.
   - If literal kernel binding to `127.0.0.1` is mandatory, research and approve a different supported rootless network or port-driver path before changing anything.
   - No AzerothCore LAN exposure until this decision is recorded.

2. Acquire and validate Docker Buildx.
   - Pin the exact version.
   - Use official Docker sources.
   - Install as a user CLI plugin.
   - Perform a disposable local build.
   - Preserve the rootless and storage boundaries already approved.

3. Formalize the server/client compatibility and client-directory architecture.

4. Formalize the WoW documentation-corpus architecture and provenance rules.

5. Acquire the official WoW documentation corpus.

6. Acquire and inventory the official ChromieCraft-compatible client and patches.

7. Acquire the official AzerothCore source repository.

8. Pin an exact core commit.

9. Build the clean unmodded baseline.

10. Initialize databases.

11. Start authserver and worldserver locally.

12. Validate connection using the matching clean 3.3.5a client.

13. Only after baseline validation begin module research and specialized realm creation.

---

## 18. Exact recommended first step in the new chat

The first new-chat task should be:

**Review the pasta/implicit listener result and design one narrowly scoped network-boundary validation operation using an independent LAN peer, without changing the current Docker network driver or exposing AzerothCore.**

If an independent LAN peer is not available, record that constraint and decide whether to defer the network assertion while proceeding with Buildx and strictly local-only AzerothCore development.

Do not begin Codex execution automatically.

First confirm understanding of this handoff and summarize the current state without repeating the entire document.
:::

This is the correct checkpoint for the new conversation.
