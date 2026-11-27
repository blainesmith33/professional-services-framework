# Conversation Continuation

- Conversation ID: `6a5701a2-4fb0-83e8-a170-9a7bcd5a512a`
- Exported: 2026-08-25T22:18:02.278Z
- Scope: human-visible user/assistant messages on the active conversation branch
- Raw source: matching .raw.json archive serialized from the same page-resident conversation object

---

## User

if we download chromiecraft, it has the client files

## Assistant

Correct. I’m checking exactly what the current ChromieCraft package includes and how that differs from AzerothCore’s separate client-data requirement so we don’t duplicate or misclassify the files.

## Assistant

{"system1_search_query":[{"q":"site:chromiecraft.com download client ChromieCraft 3.3.5a client files"},{"q":"site:azerothcore.org client data maps vmaps mmaps dbc AzerothCore docker client-data"},{"q":"site:github.com/azerothcore/azerothcore-wotlk inst_download_client_data wowgaming client-data"}],"response_length":"long"}

## Assistant

Correct. The ChromieCraft download is a **complete clean WoW 3.3.5a client**, with ChromieCraft’s realmlist already configured. It contains the game client files we need for client validation and for later AzerothCore data extraction. citeturn495388search0turn495388search4

But there are two different things:

### Full WoW client

The ChromieCraft package contains items such as:

```text
Wow.exe
Data/
Interface/
WTF/
realmlist.wtf
MPQ archives
```

That becomes:

`CLT-CHROMIECRAFT-001`

It can be used to:

- Connect to ChromieCraft
- Connect to our clean AzerothCore realm after changing or switching the realmlist
- Validate client compatibility
- Run AzerothCore’s compiled extraction tools

### AzerothCore server data

The server does not directly read the entire WoW client installation. It needs extracted server-side datasets:

```text
dbc/
maps/
vmaps/
mmaps/
```

AzerothCore documents two ways to obtain these:

1. Download pre-extracted AzerothCore data.
2. Compile the extractor tools and run them against a compatible 3.3.5a client. citeturn495388search1turn495388search5turn495388search12

The ChromieCraft client can supply the original client files from which those datasets are generated.

## Better project sequence

This means we should **not use AzerothCore’s automatic client-data download yet**. Instead:

```text
1. Build the clean AzerothCore server/tooling image.
2. Acquire and verify the ChromieCraft 3.3.5a client.
3. Preserve it as CLT-CHROMIECRAFT-001.
4. Create a protected clean-client derivative for our local realm if necessary.
5. Use the compiled AzerothCore extractors against that client.
6. Record the generated DBC/maps/VMaps/MMaps as a governed server-data set.
7. Start databases and servers only afterward.
```

This gives us stronger provenance:

```text
Pinned AzerothCore source
        +
Verified ChromieCraft 3.3.5a client
        |
        v
Pinned extractor binaries
        |
        v
Governed server-data output
```

The ChromieCraft client should remain outside Git and on the reserved client-storage side of the project. We should checksum and inventory it, preserve the original package, and avoid installing the optional HD patches into the protected clean copy. ChromieCraft identifies those HD patches separately and describes the primary client as clean 3.3.5a. citeturn495388search7turn495388search13

So the clean baseline **image build remains the correct next operation**, but its rules should explicitly:

- Build the server and extraction tools.
- Skip the client-data service.
- Avoid downloading pre-extracted data.
- Avoid starting databases or servers.
- Produce verified binaries and extractor tools only.

Then we acquire ChromieCraft and use its client files during the separate extraction phase.

## User

lets do i

## Assistant

I’m converting the next step into a build-only operation: compile the clean server and extractor tooling from the pinned checkout, while explicitly blocking ChromieCraft/client acquisition, pre-extracted data, databases, service startup, and port publication.

## Assistant

{"system1_search_query":[{"q":"site:github.com/azerothcore/azerothcore-wotlk 34a8bd6655c02448d3da6195dcd00647f634dde3 apps/docker/Dockerfile docker-compose.yml"},{"q":"site:github.com/azerothcore/azerothcore-wotlk apps/docker/Dockerfile client-data tools authserver worldserver"},{"q":"site:azerothcore.org wiki docker build AzerothCore client data extractors"}],"response_length":"long"}

## Assistant

At the approved source pin, the upstream Dockerfile’s shared `build` stage compiles all applications and uses `TOOLS_BUILD` for extractor tooling. Separate final targets package `authserver`, `worldserver`, `db-import`, and the four extraction tools. The `client-data` target is distinct and invokes AzerothCore’s client-data downloader, so it can be excluded completely. citeturn935436view0turn301919view0

The upstream Compose definition is not appropriate for this milestone because it includes database and client-data services and defines database, authentication, world, and SOAP port publications. Direct Buildx target builds avoid those side effects. citeturn301919view1turn301919view2

The governance repository is clean at `43c22db051fd2fa2117e614fd29025b4eff92ed8`, and `CHK-ACORE-WOTLK-001` is a faithful detached checkout with structural build-context prerequisites validated. fileciteturn6file0

Paste this into Codex:

:::writing{variant="document" id="68317"}
Build, inspect, and validate the clean unmodified AzerothCore baseline server and extraction-tool images from the approved pinned checkout, preserve the successful local images and governed evidence, publish the build records, and stop before ChromieCraft acquisition, client-data extraction or download, database initialization, service startup, or port publication.

## Authoritative governance repository

`/run/media/deck/blAIneXPLAT/azerothcore/`

## Governance remote

`git@github.com:blainesmith33/blaine-azerothcore.git`

## Governance branch

`main`

## Expected governance starting commit

`43c22db051fd2fa2117e614fd29025b4eff92ed8`

Do not assume this remains current. Verify local `HEAD`, local `origin/main`, and remote `refs/heads/main` before any build or persistent write.

## Lifecycle

`S0 — Proposed`

This operation does not authorize lifecycle advancement.

## Approved source and checkout

Source identifier:

`SRC-ACORE-WOTLK-001`

Checkout identifier:

`CHK-ACORE-WOTLK-001`

Checkout path:

`/home/deck/.local/share/blAIne/azerothcore/checkouts/SRC-ACORE-WOTLK-001/`

Approved source pin:

`34a8bd6655c02448d3da6195dcd00647f634dde3`

Approved tree:

`25ad25f5fb8e119f68fef69b080934f1182ad8d6`

Expected deterministic archive SHA-256:

`26375e7744b7b767c628c3bbaba159e919b04947b647e0dfc7ba5bc77d2556b1`

## Build identifier

`BLD-ACORE-WOTLK-001`

## Approved local image tags

```text
blaine-azerothcore-authserver:src-34a8bd6655c0-clean
blaine-azerothcore-worldserver:src-34a8bd6655c0-clean
blaine-azerothcore-db-import:src-34a8bd6655c0-clean
blaine-azerothcore-tools:src-34a8bd6655c0-clean
```

These are local image tags only.

Do not add a registry hostname.

Do not push them.

## Approved persistent build-evidence path

`/home/deck/.local/share/blAIne/azerothcore/build-evidence/BLD-ACORE-WOTLK-001/`

This path may contain only operation-generated, non-secret build evidence such as:

- Buildx plain-progress logs;
- official base-image inspection;
- image-inspect JSON;
- image-history output;
- package manifests;
- binary hashes and dependency reports;
- resource inventories;
- evidence-file checksums.

Do not copy source trees, database state, client files, image tar exports, credentials, or extracted client data into this path.

## Objective

This operation must:

1. Verify the governance repository, pinned checkout, Docker, and Buildx prerequisites.
2. Reinspect the pinned Dockerfile and build targets before execution.
3. Resolve and pin the acquisition-time official Ubuntu 24.04 base-image digest.
4. Build only these pinned Dockerfile targets:
   - `worldserver`
   - `authserver`
   - `db-import`
   - `tools`
5. Compile the clean source with extractor tooling enabled.
6. Exclude:
   - `client-data`
   - development-server targets
   - database service images
   - MySQL
   - all Compose service startup
7. Load the four successful final images into the existing rootless Docker image store.
8. Validate image provenance, configuration, compiled binaries, extractor binaries, runtime dependencies, and absence of client data.
9. Preserve the four successful baseline images and expected BuildKit cache.
10. Remove all temporary inspection containers and temporary copied binaries.
11. Create and publish architecture, build manifest, execution, and validation records.
12. Stop before any client, database, server, port, or network-deployment action.

## Operating constraints

- Do not use `sudo`.
- Do not install host packages.
- Do not change SteamOS immutability.
- Do not modify the pinned source checkout.
- Do not create a source branch.
- Do not add a module.
- Do not run a source formatter or generator on the host.
- Do not run `acore.sh`.
- Do not run host CMake, Make, Ninja, Clang, GCC, or another host compiler.
- Do not use Docker Compose to perform this build.
- Do not run `docker compose build`.
- Do not run `docker compose up`.
- Do not run `docker compose run`.
- Do not build the `client-data` target.
- Do not build `Dockerfile.dev-server`.
- Do not build the Compose `ac-database` service.
- Do not pull `mysql:8.4`.
- Do not download pre-extracted AzerothCore data.
- Do not download ChromieCraft.
- Do not download any WoW client.
- Do not invoke `inst_download_client_data`.
- Do not download `wowgaming/client-data`.
- Do not extract DBC, map, VMap, MMap, or Camera data.
- Do not mount or create a client folder.
- Do not create a database volume.
- Do not initialize, import, migrate, or connect to a database.
- Do not start `authserver`, `worldserver`, or `dbimport`.
- Do not execute any compiled AzerothCore server or extractor binary.
- Do not publish a port.
- Do not create a non-default Docker network.
- Do not alter the firewall, router, DNS, VPN, proxy, tunnel, ingress, RootlessKit, or `pasta`.
- Do not change Docker context.
- Do not create, rename, remove, or switch Buildx builders.
- Do not install QEMU.
- Do not register `binfmt_misc`.
- Do not use a privileged container.
- Do not use host networking.
- Do not authenticate to a registry.
- Do not push an image.
- Do not export images with `docker save`.
- Do not run broad Docker or BuildKit pruning.
- Do not delete unrelated Docker images, cache, networks, volumes, or containers.
- Do not modify Docker daemon or CLI configuration.
- Do not rewrite governance Git history.
- Do not force push.
- Do not advance beyond `S0 — Proposed`.

## Authorized network access

Network access is authorized only for:

- the governance Git remote;
- read-only official AzerothCore upstream verification;
- anonymous access to the official Docker Hub Ubuntu image repository;
- Ubuntu package repositories reached by the pinned upstream Dockerfile during the image build.

The build must not deliberately contact:

- ChromieCraft;
- `wowgaming/client-data`;
- module repositories;
- MySQL registries;
- game-client mirrors;
- private registries;
- unrelated package or script hosts.

The operation must review the build logs for unexpected acquisition endpoints.

## Phase 1 — Governance repository preflight

Before building or creating evidence files:

1. Resolve the canonical governance repository root.
2. Confirm:
   - it is a Git repository;
   - active branch is `main`;
   - working tree is clean;
   - no merge, rebase, cherry-pick, revert, bisect, or sequencer operation is active;
   - `origin` is exactly the authorized governance remote;
   - local `HEAD`, local `origin/main`, and remote `main` are identical;
   - expected starting commit remains an ancestor;
   - ADR-0015, RUN-0015, VAL-0015, `SRC-ACORE-WOTLK-001`, and `CHK-ACORE-WOTLK-001` exist;
   - lifecycle remains `S0 — Proposed`.
3. Capture:
   - starting commit;
   - recent eight commits;
   - tracked-file count;
   - governance filesystem and free space.
4. Stop before building if:
   - the governance tree is dirty;
   - remote and local differ;
   - required checkout governance is absent;
   - another Git operation is active.

## Phase 2 — Checkout integrity gate

Verify the internal checkout before any registry access:

```bash
git -C /home/deck/.local/share/blAIne/azerothcore/checkouts/SRC-ACORE-WOTLK-001 \
  remote -v

git -C /home/deck/.local/share/blAIne/azerothcore/checkouts/SRC-ACORE-WOTLK-001 \
  rev-parse HEAD

git -C /home/deck/.local/share/blAIne/azerothcore/checkouts/SRC-ACORE-WOTLK-001 \
  rev-parse HEAD^{tree}

git -C /home/deck/.local/share/blAIne/azerothcore/checkouts/SRC-ACORE-WOTLK-001 \
  status --short --branch

git -C /home/deck/.local/share/blAIne/azerothcore/checkouts/SRC-ACORE-WOTLK-001 \
  diff --check

git -C /home/deck/.local/share/blAIne/azerothcore/checkouts/SRC-ACORE-WOTLK-001 \
  diff-files --quiet

git -C /home/deck/.local/share/blAIne/azerothcore/checkouts/SRC-ACORE-WOTLK-001 \
  diff-index --quiet HEAD --

git -C /home/deck/.local/share/blAIne/azerothcore/checkouts/SRC-ACORE-WOTLK-001 \
  fsck --full --strict
```

Recalculate the streamed deterministic archive digest.

Require:

- official origin;
- detached `HEAD`;
- exact approved pin;
- exact approved tree;
- clean working tree and index;
- no untracked or ignored source path;
- strict Git integrity PASS;
- archive digest unchanged;
- `.git` remains a self-contained directory;
- no alternates, hardlinks, partial-clone, promisor, or linked-worktree dependency;
- blocking symlink remains exact and valid;
- all 42 executable modes remain valid.

If any source property differs, stop before build.

## Phase 3 — Static pinned-build-definition gate

Inspect, but do not modify:

```text
apps/docker/Dockerfile
docker-compose.yml
.dockerignore
CMakeLists.txt
modules/
```

Confirm at the approved pin:

- Dockerfile path is `apps/docker/Dockerfile`;
- final targets include:
  - `authserver`
  - `worldserver`
  - `db-import`
  - `client-data`
  - `tools`;
- the shared `build` stage uses:
  - `APPS_BUILD=all`;
  - configurable `TOOLS_BUILD`;
  - source copies from `CMakeLists.txt`, `conf`, `deps`, `src`, and `modules`;
  - a BuildKit bind mount of `.git`;
- the `tools` target packages:
  - `map_extractor`;
  - `mmaps_generator`;
  - `vmap4_assembler`;
  - `vmap4_extractor`;
- the `client-data` target is separate and would invoke the client-data downloader;
- `.dockerignore` does not remove `.git`;
- the checkout’s `modules/` path contains no custom module added by blAIne.

Calculate and record SHA-256 values for:

- `apps/docker/Dockerfile`;
- `docker-compose.yml`;
- `.dockerignore`;
- `CMakeLists.txt`.

Require the Dockerfile hash to match the existing source manifest where already recorded.

If target names or build behavior differ from the governed source inventory, stop.

## Phase 4 — Docker and host preflight

Capture:

```bash
id
uname -s
uname -m
nproc
grep -E 'MemTotal|MemAvailable|SwapTotal|SwapFree' /proc/meminfo
df -h /home/deck
df -h /home/deck/.local/share/docker

docker version
docker compose version
docker buildx version
docker buildx ls
docker buildx inspect rootless
docker context show
docker info
systemctl --user is-active docker
systemctl --user is-enabled docker
```

Confirm:

- user is `deck`, UID 1000;
- host is Linux AMD64;
- active Docker context is `rootless`;
- builder is the existing context-derived `rootless` Docker-driver builder;
- Buildx remains v0.35.0;
- Docker storage remains `fuse-overlayfs`;
- Docker data root remains internal;
- containerd snapshotter remains disabled;
- rootful daemon and socket remain absent;
- no additional builder exists;
- at least 100 GiB of internal free storage is available;
- available memory plus configured swap is sufficient for a native parallel C++ build.

Use 8 GiB as the minimum available-memory-plus-free-swap gate.

If below that gate, stop before building and report the measured resources.

Do not create swap or alter resource configuration.

## Phase 5 — Baseline Docker resource inventory

Before resolving images, capture:

```bash
docker ps -a --no-trunc
docker image ls --no-trunc
docker network ls
docker volume ls
docker buildx du --builder rootless
```

Record:

- existing containers;
- existing images;
- existing networks;
- existing volumes;
- current BuildKit cache.

Confirm none of the four approved image tags already exists.

If an approved target tag already exists:

- record its image ID, labels, creation time, and source revision;
- stop rather than overwrite or retag it automatically.

Confirm no previous `BLD-ACORE-WOTLK-001` validation container or evidence directory exists.

If the evidence directory exists with unexplained content, stop.

## Phase 6 — Create the governed evidence directory

Create:

`/home/deck/.local/share/blAIne/azerothcore/build-evidence/BLD-ACORE-WOTLK-001/`

Require:

- owner `deck:deck`;
- mode `0700`;
- internal ext4 storage;
- no symlink in its canonical path;
- no preexisting unexplained content.

Create subdirectories:

```text
logs/
image-inspect/
image-history/
package-manifests/
binary-evidence/
resource-inventory/
base-image/
```

Do not put credentials or environment files there.

## Phase 7 — Resolve and pin Ubuntu 24.04

Resolve:

`docker.io/library/ubuntu:24.04`

Use official Docker/Buildx image-inspection commands without registry authentication.

Capture:

- registry/repository identity;
- tag;
- OCI/Docker manifest-list digest;
- Linux AMD64 child-manifest digest;
- media types;
- architecture;
- OS;
- inspection timestamp.

Save raw and human-readable inspection output under:

`base-image/`

Require:

- repository is `docker.io/library/ubuntu`;
- tag is `24.04`;
- a Linux AMD64 manifest exists;
- resolved digest is a valid SHA-256;
- no authentication occurred.

Define:

```text
UBUNTU_PIN=24.04@sha256:<resolved-index-or-manifest-digest>
```

Use the resolved pinned value in all four builds.

Do not build against the moving tag alone.

Record whether the selected digest is an image index or direct Linux AMD64 manifest.

## Phase 8 — Define common build parameters

All four builds must use:

```text
builder: rootless
platform: linux/amd64
Dockerfile: apps/docker/Dockerfile
context: CHK-ACORE-WOTLK-001
output: --load into local rootless Docker image store
progress: plain
pull check: enabled
provenance export: disabled
SBOM export: disabled
registry push: prohibited
```

Use these explicit build arguments:

```text
UBUNTU_VERSION=<UBUNTU_PIN>
TZ=Etc/UTC
USER_ID=1000
GROUP_ID=1000
DOCKER_USER=acore
CTOOLS_BUILD=all
CTYPE=RelWithDebInfo
CCACHE_CPP2=true
CSCRIPTPCH=OFF
CSCRIPTS=static
CMODULES=static
CSCRIPTS_DEFAULT_LINKAGE=static
CWITH_WARNINGS=ON
CMAKE_EXTRA_OPTIONS=
```

Do not add a source-modifying CMake option.

Do not enable a custom module.

Do not use a cache exporter or external cache service.

Use only the existing rootless builder’s internal cache.

Apply these labels to every final image:

```text
org.opencontainers.image.source=https://github.com/azerothcore/azerothcore-wotlk
org.opencontainers.image.revision=34a8bd6655c02448d3da6195dcd00647f634dde3
org.blaine.project=blaine-azerothcore
org.blaine.build-id=BLD-ACORE-WOTLK-001
org.blaine.source-id=SRC-ACORE-WOTLK-001
org.blaine.checkout-id=CHK-ACORE-WOTLK-001
org.blaine.baseline=clean-unmodified
```

## Phase 9 — Build the worldserver target first

From the approved checkout, run a direct Buildx build equivalent to:

```bash
set -o pipefail

docker buildx build \
  --builder rootless \
  --platform linux/amd64 \
  --file apps/docker/Dockerfile \
  --target worldserver \
  --pull \
  --load \
  --progress=plain \
  --provenance=false \
  --sbom=false \
  --tag blaine-azerothcore-worldserver:src-34a8bd6655c0-clean \
  --build-arg "UBUNTU_VERSION=${UBUNTU_PIN}" \
  --build-arg "TZ=Etc/UTC" \
  --build-arg "USER_ID=1000" \
  --build-arg "GROUP_ID=1000" \
  --build-arg "DOCKER_USER=acore" \
  --build-arg "CTOOLS_BUILD=all" \
  --build-arg "CTYPE=RelWithDebInfo" \
  --build-arg "CCACHE_CPP2=true" \
  --build-arg "CSCRIPTPCH=OFF" \
  --build-arg "CSCRIPTS=static" \
  --build-arg "CMODULES=static" \
  --build-arg "CSCRIPTS_DEFAULT_LINKAGE=static" \
  --build-arg "CWITH_WARNINGS=ON" \
  --build-arg "CMAKE_EXTRA_OPTIONS=" \
  --label "org.opencontainers.image.source=https://github.com/azerothcore/azerothcore-wotlk" \
  --label "org.opencontainers.image.revision=34a8bd6655c02448d3da6195dcd00647f634dde3" \
  --label "org.blaine.project=blaine-azerothcore" \
  --label "org.blaine.build-id=BLD-ACORE-WOTLK-001" \
  --label "org.blaine.source-id=SRC-ACORE-WOTLK-001" \
  --label "org.blaine.checkout-id=CHK-ACORE-WOTLK-001" \
  --label "org.blaine.baseline=clean-unmodified" \
  . 2>&1 |
tee /home/deck/.local/share/blAIne/azerothcore/build-evidence/BLD-ACORE-WOTLK-001/logs/worldserver-build.log
```

Do not use host networking.

Record:

- start and end timestamps;
- exit status;
- wall-clock duration;
- build instance and driver;
- resolved base-image digest;
- CMake configure result;
- compiler identity;
- successful compilation and install result;
- image export/load result;
- warnings;
- cache usage;
- final image ID.

If this build fails:

- stop before attempting other targets;
- preserve the log and BuildKit cache;
- remove any operation-created incomplete target tag if one exists without a successful final export;
- create accurate failure governance records;
- do not claim baseline build PASS.

## Phase 10 — Build the remaining targets

Only after worldserver succeeds, build in this order:

1. `authserver`
2. `db-import`
3. `tools`

Use the same context, pinned base digest, build arguments, labels, builder, platform, and output policy.

Targets and tags:

```text
authserver
  -> blaine-azerothcore-authserver:src-34a8bd6655c0-clean

db-import
  -> blaine-azerothcore-db-import:src-34a8bd6655c0-clean

tools
  -> blaine-azerothcore-tools:src-34a8bd6655c0-clean
```

Save a separate plain-progress log for each target.

Require each command to exit zero.

The subsequent builds should reuse the validated shared BuildKit compilation layers. Record actual cache behavior rather than assuming it.

Do not build:

```text
client-data
dev
skeleton as a final image
runtime as a final image
build as a final image
```

Do not invoke Compose.

## Phase 11 — Build-log containment audit

After all four builds succeed, scan all four logs.

Record unique network/acquisition references.

Require expected build-time activity to be limited to:

- official Ubuntu base-image resolution;
- Ubuntu package repository metadata and packages;
- local source-context transfer;
- local `.git` bind use;
- BuildKit cache;
- local image export.

Require zero executed references to:

```text
inst_download_client_data
wowgaming/client-data
data.zip
ChromieCraft
git clone
module catalogue
mysql:8.4
ac-database
docker compose up
```

A textual occurrence originating solely from source-file transfer metadata is not automatically execution evidence. Distinguish text presence from an executed build step.

If an unexpected downloader, registry, repository, or script was actually executed, classify the build as containment FAIL and stop before publication of a PASS.

## Phase 12 — Image inventory and provenance validation

For each of the four final image tags, capture:

```bash
docker image inspect <tag>
docker history --no-trunc <tag>
```

Store inspect JSON and history output under the evidence path.

Record:

- tag;
- full image ID;
- creation timestamp;
- architecture;
- OS;
- total image size;
- layers;
- labels;
- configured user;
- entrypoint;
- command;
- environment;
- declared volumes;
- exposed ports;
- repo digests, if any.

Require for every image:

- OS `linux`;
- architecture `amd64`;
- exact source-revision label;
- exact build identifier;
- exact source and checkout identifiers;
- clean-baseline label;
- no repository push digest required;
- no exposed host port;
- no secret-bearing label;
- no credential value added by this operation.

Image-specific expectations:

### Authserver

- target description corresponds to AzerothCore Auth Server;
- binary path exists:
  `/azerothcore/env/dist/bin/authserver`;
- configured command is `authserver`;
- database-update environment remains disabled in the image;
- user is non-root.

### Worldserver

- target description corresponds to AzerothCore World Server;
- binary path exists:
  `/azerothcore/env/dist/bin/worldserver`;
- configured command is `worldserver`;
- database-update environment remains disabled in the image;
- user is non-root.

### DB import

- target description corresponds to the database import tool;
- binary path exists:
  `/azerothcore/env/dist/bin/dbimport`;
- source-controlled SQL data exists in the image;
- no database exists or is connected;
- no database import command is executed;
- user is non-root.

### Tools

Require these executable paths:

```text
/azerothcore/env/dist/bin/map_extractor
/azerothcore/env/dist/bin/mmaps_generator
/azerothcore/env/dist/bin/vmap4_assembler
/azerothcore/env/dist/bin/vmap4_extractor
```

Require client-data output directories to exist but contain no extracted client-data files.

Do not execute any of these binaries.

## Phase 13 — Non-service binary inspection

Ephemeral validation containers are authorized only for shell-based inspection.

They must:

- use `--network none`;
- publish no ports;
- use no host bind mount;
- use no volume;
- drop all capabilities;
- use `no-new-privileges`;
- override the AzerothCore entrypoint;
- never invoke the server, database-import, or extractor executable;
- be automatically removed.

For each image, run shell-only checks such as:

```bash
docker run --rm \
  --network none \
  --read-only \
  --cap-drop ALL \
  --security-opt no-new-privileges \
  --entrypoint /bin/sh \
  <image> \
  -c '<test paths, permissions, sha256sum, ldd, package inventory>'
```

Do not run an AzerothCore binary.

Capture:

- `test -x` results for expected binaries;
- SHA-256 of expected binaries;
- `ldd` output where available;
- zero unresolved shared-library dependencies;
- direct package manifest from `dpkg-query`;
- `/etc/os-release`;
- effective UID/GID;
- data-directory file counts.

Save sorted package manifests and dependency output under the evidence path.

If `ldd` is unavailable in an image:

- copy the expected binary from a stopped, never-started container to an owner-only temporary directory;
- inspect it with host `file`, `readelf`, and `sha256sum`;
- delete the copied binary after recording results.

Do not retain duplicate compiled binaries in the evidence directory.

Require no inspection container remains afterward.

## Phase 14 — Compiled-output validation

Record SHA-256 and file characteristics for:

```text
authserver
worldserver
dbimport
map_extractor
mmaps_generator
vmap4_assembler
vmap4_extractor
```

Require:

- regular executable files;
- Linux AMD64 ELF format;
- nonzero size;
- no unresolved runtime library from the final image;
- consistent source-revision evidence where embedded and statically inspectable;
- no binary execution.

Record configuration-template inventory from `/azerothcore/env/ref/etc`.

Do not generate active configuration files.

Do not place database credentials into configuration.

## Phase 15 — Client-data non-acquisition validation

For all four images and host operation paths, verify:

- no ChromieCraft archive or directory exists;
- no WoW client directory was created;
- no `Data/` client tree was mounted;
- no downloaded DBC file exists;
- no extracted map file exists;
- no VMap or MMap output exists;
- no Camera data was generated;
- no client-data Docker volume exists;
- no image tagged as a client-data target exists;
- no container named for client-data exists;
- no evidence of `inst_download_client_data` execution exists.

Empty skeleton directories created by the Dockerfile are acceptable.

Record empty versus populated client-data paths accurately.

## Phase 16 — Database and service non-execution validation

Confirm:

- zero database container;
- zero MySQL image introduced;
- zero database volume;
- zero database network;
- zero authserver process;
- zero worldserver process;
- zero dbimport process;
- zero server container;
- zero service restart policy activated;
- zero published port;
- zero host listener created by this operation.

Capture:

```bash
docker ps -a --no-trunc
docker network ls
docker volume ls
ss -ltnup
```

Compare against preflight.

The temporary shell inspection containers must already be removed.

Do not expose exact default upstream ports as approved deployment ports in the governance conclusion.

## Phase 17 — Final Docker-resource validation

Capture:

```bash
docker image ls --no-trunc
docker buildx du --builder rootless
docker buildx ls
docker buildx inspect rootless
docker context show
docker info
```

Require:

- exactly the four approved final local image tags were intentionally added;
- no client-data image;
- no MySQL image;
- no dev-server image;
- no unexpected final image;
- no container remains;
- no new non-default network remains;
- no volume remains;
- builder remains `rootless`;
- Docker context remains `rootless`;
- storage remains `fuse-overlayfs`;
- Docker configuration hashes remain unchanged;
- expected BuildKit cache may remain.

Record:

- pre-build cache size;
- post-build cache size;
- reclaimable cache;
- image sizes;
- total additional Docker storage.

Do not prune cache.

## Phase 18 — Evidence integrity

Generate a sorted SHA-256 manifest for every regular evidence file beneath:

`/home/deck/.local/share/blAIne/azerothcore/build-evidence/BLD-ACORE-WOTLK-001/`

Save it as:

`evidence-sha256.txt`

Do not include the checksum file in its own input.

Record:

- evidence root;
- file count;
- total evidence size;
- checksum-manifest SHA-256.

Confirm evidence contains no:

- password;
- token;
- cookie;
- private key;
- authorization header;
- Docker credential;
- private network address;
- client file;
- extracted game data;
- source archive;
- image export.

## Phase 19 — Create the build architecture decision

Create:

`records/decisions/ADR-0016-clean-unmodified-azerothcore-baseline-image-build.md`

The accepted decision must state:

> Build the clean pinned AzerothCore baseline from `CHK-ACORE-WOTLK-001` using the existing rootless Buildx Docker-driver builder, a recorded official Ubuntu 24.04 digest, and direct Dockerfile target builds for `authserver`, `worldserver`, `db-import`, and `tools`; preserve those four local images and internal BuildKit cache; and exclude client-data acquisition, database execution, service startup, Compose orchestration, and port publication.

Record:

- build identifier;
- source and checkout identifiers;
- pin and tree;
- Dockerfile identity;
- base-image digest;
- rootless builder;
- native Linux AMD64 scope;
- direct Buildx rationale;
- why Compose is excluded;
- why `client-data` is excluded;
- why DB-import may be built but not run;
- extractor-tools purpose;
- relationship to future ChromieCraft acquisition;
- image naming;
- image retention;
- cache policy;
- evidence path;
- package mutability limitation;
- reproducibility classification;
- update/rebuild procedure;
- rollback/removal procedure;
- no database/client/server authorization;
- lifecycle remains `S0 — Proposed`.

The reproducibility classification must distinguish:

- pinned source identity;
- pinned Ubuntu base-image digest;
- acquisition-time Ubuntu package versions;
- non-hermetic package-repository dependency.

Do not claim the build is fully hermetic.

## Phase 20 — Create build-management documentation

Create:

`docs/build/azerothcore-clean-baseline-image-build-management.md`

Document:

- build identifier;
- source checkout;
- four target images;
- exact build targets;
- common build arguments;
- base-image pin policy;
- rootless Buildx invocation;
- no-Compose policy for this milestone;
- image labels;
- evidence layout;
- binary validation;
- package-manifest capture;
- expected cache;
- rebuild procedure;
- image removal procedure;
- failure recovery;
- client-data exclusion;
- database/startup exclusion;
- later ChromieCraft relationship;
- later extraction boundary;
- later database boundary;
- later runtime boundary.

## Phase 21 — Create the build manifest

Create:

`manifests/builds/BLD-ACORE-WOTLK-001.md`

Record at minimum:

- build identifier;
- date and timezone;
- source identifier;
- checkout identifier;
- source pin;
- tree;
- source archive digest;
- Dockerfile path and SHA-256;
- Docker engine;
- Compose version, although Compose was not used;
- Buildx version;
- builder name and driver;
- BuildKit version;
- host OS and architecture;
- build platform;
- Ubuntu tag;
- Ubuntu index digest;
- Ubuntu AMD64 manifest digest;
- direct package versions or package-manifest hashes;
- common build arguments;
- target name;
- local image tag;
- image ID;
- image creation timestamp;
- image size;
- user;
- entrypoint;
- command;
- labels;
- exposed-port result;
- expected binary paths;
- binary SHA-256 values;
- dependency resolution result;
- configuration-template result;
- client-data result;
- database result;
- service result;
- build-log hash;
- inspect/history hash;
- evidence root and checksum-manifest hash;
- BuildKit cache result;
- source cleanliness before and after;
- image-build status;
- runtime status;
- next validation boundary.

State explicitly:

- four images built or the exact partial result;
- images remain local;
- no registry push;
- no client data;
- no database initialization;
- no service startup;
- no port publication;
- no ChromieCraft acquisition.

## Phase 22 — Create execution and validation records

Create:

`records/executions/RUN-0016-build-clean-unmodified-azerothcore-baseline-images.md`

Create:

`records/validations/VAL-0016-clean-unmodified-azerothcore-baseline-image-build-validation.md`

RUN-0016 must include:

- date and timezone;
- lifecycle;
- objective;
- authorized paths;
- governance starting state;
- checkout integrity;
- pinned-definition inspection;
- host-resource preflight;
- Docker/Buildx preflight;
- starting resource inventory;
- evidence-directory creation;
- base-image resolution;
- exact build commands;
- target order;
- per-target timestamps and exit codes;
- per-target cache behavior;
- acquisition endpoints observed;
- per-image identity;
- binary hashes;
- dependency checks;
- package-manifest hashes;
- client-data containment;
- database/service containment;
- cleanup;
- residual cache;
- evidence checksum;
- files created and updated;
- staged audit;
- commit and push;
- final refs;
- lifecycle.

VAL-0016 must evaluate:

- governance synchronization;
- exact approved checkout;
- detached clean source;
- source pin and tree;
- archive digest;
- Dockerfile identity;
- no custom module;
- host resource gate;
- rootless Docker unchanged;
- Buildx version and builder;
- official Ubuntu repository;
- pinned Ubuntu digest;
- worldserver build;
- authserver build;
- db-import build;
- tools build;
- correct image labels;
- correct Linux AMD64 platform;
- correct image users and commands;
- expected binaries;
- binary hashes;
- library dependency resolution;
- package manifests;
- no client-data target;
- no client-data downloader;
- no ChromieCraft;
- no MySQL image;
- no database volume or operation;
- no service/server execution;
- no port publication;
- no Compose build/up/run;
- no registry authentication/push;
- no privileged helper;
- no extra builder;
- inspection-container cleanup;
- only four intended final images;
- expected cache retained without pruning;
- source remains clean after build;
- evidence integrity;
- documentation accuracy;
- no secret or restricted asset published;
- commit and push;
- final refs;
- lifecycle remains S0.

Do not mark full PASS unless all four image targets, binary validation, containment checks, evidence publication, normal push, and final remote verification pass.

## Phase 23 — Update current project documentation

Update `README.md` minimally.

If all four builds pass, state:

- `BLD-ACORE-WOTLK-001` is the clean unmodified baseline image build;
- source is `CHK-ACORE-WOTLK-001` at the approved pin;
- four local images exist:
  - authserver;
  - worldserver;
  - database-import tooling;
  - extraction tooling;
- Ubuntu base digest is recorded;
- compiled server and extractor binaries passed static/runtime-dependency inspection without execution;
- no client data was downloaded or extracted;
- ChromieCraft has not yet been downloaded;
- no database was initialized;
- no service was started;
- no port was published;
- images remain local and were not pushed.

Update the sequence:

1. Established: internet-access boundaries.
2. Established: rootless Buildx.
3. Established: official source pin.
4. Established: faithful internal checkout.
5. Established, if PASS: clean baseline server/tool images.
6. Next: acquire and govern the ChromieCraft clean 3.3.5a client as a separate client artifact.
7. Then validate the compiled extractors against an approved protected client copy.
8. Database initialization remains later.
9. Server startup remains later.
10. Network exposure remains later.

Update:

`docs/requirements/server-build-sequence-requirements.md`

Add requirements that:

- the four approved clean images are the only outputs of this build milestone;
- client-data image construction is prohibited for this baseline;
- client files come from a separately governed client acquisition;
- extractor execution is a later operation;
- database-import image construction does not authorize database import;
- image creation does not authorize server startup;
- images remain local until registry governance exists;
- package-repository mutability must be recorded.

Do not modify historical RUN-0015 or VAL-0015.

## Phase 24 — Stage and audit governance changes

Stage only intended governance Markdown and current-document changes.

Do not stage:

- build logs;
- inspect JSON;
- package manifests;
- copied binaries;
- Docker images;
- BuildKit cache;
- source checkout content;
- client data;
- database files;
- credentials.

Review:

```bash
git status --short
git diff --cached --stat
git diff --cached --name-status
git diff --cached --check
git diff --cached
```

Confirm:

- all staged objects are regular text governance files;
- no binary or executable;
- no evidence-directory content;
- no source vendoring;
- no image export;
- no secret or credential;
- no private network detail;
- no client or Blizzard asset;
- no database;
- no unrelated change;
- no historical evidence rewrite;
- no lifecycle advancement.

## Phase 25 — Commit and push

If full build validation passes, commit:

`Build clean AzerothCore baseline images`

Push normally to `origin/main`.

After the first push, complete RUN-0016 and VAL-0016 with real commit and remote evidence.

If required, create one validation-only commit:

`Record clean AzerothCore image validation`

Push normally.

Do not force push.

If technical build is partial or fails:

- record the exact partial result;
- do not use the full-PASS commit wording;
- use an accurate failure or partial-evidence commit only if governance records are complete and truthful;
- preserve successful images and cache unless corruption is detected;
- do not proceed to ChromieCraft acquisition.

## Phase 26 — Final verification

Capture:

```bash
git -C /run/media/deck/blAIneXPLAT/azerothcore status --short --branch
git -C /run/media/deck/blAIneXPLAT/azerothcore rev-parse HEAD
git -C /run/media/deck/blAIneXPLAT/azerothcore rev-parse origin/main
git -C /run/media/deck/blAIneXPLAT/azerothcore ls-remote origin refs/heads/main

git -C /home/deck/.local/share/blAIne/azerothcore/checkouts/SRC-ACORE-WOTLK-001 \
  rev-parse HEAD

git -C /home/deck/.local/share/blAIne/azerothcore/checkouts/SRC-ACORE-WOTLK-001 \
  rev-parse HEAD^{tree}

git -C /home/deck/.local/share/blAIne/azerothcore/checkouts/SRC-ACORE-WOTLK-001 \
  status --short --branch

docker image inspect \
  blaine-azerothcore-authserver:src-34a8bd6655c0-clean \
  blaine-azerothcore-worldserver:src-34a8bd6655c0-clean \
  blaine-azerothcore-db-import:src-34a8bd6655c0-clean \
  blaine-azerothcore-tools:src-34a8bd6655c0-clean

docker ps -a
docker network ls
docker volume ls
docker buildx du --builder rootless
docker buildx inspect rootless
docker context show
docker info
```

Confirm:

- governance refs match;
- governance tree is clean;
- starting history remains an ancestor;
- source checkout remains detached, exact, and clean;
- all four images remain present;
- image IDs match the build manifest;
- no client-data image;
- no MySQL image introduced;
- no validation container remains;
- no database volume;
- no non-default operation network;
- no port/listener created;
- Docker remains rootless;
- Buildx remains v0.35.0;
- storage remains `fuse-overlayfs`;
- no ChromieCraft or client data exists;
- lifecycle remains `S0 — Proposed`.

## Final report

Report:

- PASS, PARTIAL, or FAIL;
- governance starting commit;
- build identifier;
- source and checkout identifiers;
- source pin and tree;
- Dockerfile hash;
- host resources;
- Docker, Compose, Buildx, and BuildKit versions;
- builder and storage driver;
- Ubuntu tag and pinned digests;
- exact common build arguments;
- each target’s result;
- each final image tag, ID, size, user, entrypoint, and command;
- each expected binary’s SHA-256;
- dependency validation;
- package-manifest hashes;
- acquisition endpoints observed;
- client-data containment;
- database containment;
- service and port containment;
- evidence path and checksum;
- residual BuildKit cache;
- files created;
- files updated;
- commits;
- final governance refs;
- final governance status;
- source status;
- warnings;
- confirmation that no ChromieCraft/client, pre-extracted data, database initialization, server startup, port publication, image push, Compose orchestration, privileged helper, or source modification occurred;
- confirmation that lifecycle remains `S0 — Proposed`.
:::

This produces the four artifacts we need while reserving ChromieCraft acquisition and extractor execution for the next two separate operations.

## User

alright, that's running. I think this will end it for the night. we should do a hand-off after this is finished and prepare for tomorrow.

## Assistant

Agreed. Once Codex finishes, send the complete result here. I’ll review it and create a clean handoff covering:

- Current repository and runtime state
- Exact commits, images, hashes, and evidence produced
- Any failures, warnings, or unresolved build issues
- What was deliberately not done
- Current governance and lifecycle state
- The first recommended operation tomorrow
- The ChromieCraft client-acquisition sequence and its relationship to extractor validation
- A copyable starting prompt for the next chat

Tomorrow’s path will depend on tonight’s result:

- **PASS:** acquire and govern the ChromieCraft 3.3.5a client.
- **PARTIAL/FAIL:** preserve successful images and cache, then remediate the exact build failure before acquiring the client.

## User

if you had to guess how long this would have taken for a normal coder to write as much as we did tonight, how much work do you think we've done tonight?

## Assistant

A reasonable estimate is **35–60 hours of competent engineering work**, excluding the image build currently running.

That is roughly **one full workweek to a week and a half** for a normal developer working carefully. Someone unfamiliar with rootless Docker, Git object management, AzerothCore, and evidence-driven governance could easily take **60–100 hours**.

The work was not merely “writing code.” Tonight included:

- Designing the multi-stage implementation sequence and failure boundaries
- Installing and debugging Docker Buildx under rootless Docker
- Resolving the `default` versus `rootless` builder behavior
- Running direct and Compose build validation
- Acquiring and cryptographically pinning a 1.3 GiB upstream Git repository
- Auditing more than 10,000 source paths, file modes, symlinks, licensing, and build definitions
- Diagnosing the exFAT symlink incompatibility
- Designing and creating an independent ext4 source checkout
- Proving that checkout had no hardlink, alternates, linked-worktree, or external-object dependency
- Validating the exact commit, tree, executable modes, symlink, archive digest, and Docker build-context structure
- Writing and publishing ADRs, manifests, run records, validation records, requirements, operating policies, and README updates
- Designing the currently running governed image-build operation with containment, provenance, and validation requirements

A conventional developer might have gotten to “the source compiles” faster by skipping most controls. But reproducing what we actually accomplished—**traceable source identity, controlled storage placement, validated tooling, clean Git state, documented failure handling, and auditable operational boundaries**—is much closer to senior DevOps, release engineering, systems architecture, and technical-governance work combined.

My best estimate by role:

| Work category | Conventional effort |
|---|---:|
| Docker/Buildx setup and troubleshooting | 4–8 hours |
| Source acquisition, pinning, and integrity audit | 6–12 hours |
| Filesystem diagnosis and checkout remediation | 5–10 hours |
| Build-definition and dependency analysis | 4–8 hours |
| Governance records, manifests, and documentation | 10–18 hours |
| Review, Git publication, and final verification | 4–8 hours |
| **Estimated total** | **33–64 hours** |

The image-build operation currently running could add another **6–15 hours of human engineering effort**, especially if compilation or packaging exposes compatibility problems.

So, by the end of tonight, the total output will likely represent approximately **40–75 professional engineering hours**—around **one to two normal workweeks**—compressed into one evening.

## Assistant

The build completed with a clean **PASS**. This is the correct stopping point for tonight.

The major technical milestone is established:

- Four clean local AzerothCore images were built successfully.
- All seven server/import/extractor binaries passed static inspection and dependency checks.
- The pinned source remained detached, clean, and unmodified.
- No client files, database state, service process, container, volume, published port, or unauthorized image were introduced.
- Governance documentation was committed and pushed.
- Final repository state is clean at `fe8b078de121c48bf450817aac6eed210f444fc6`. fileciteturn7file0

The approximately 55-minute Codex execution itself represents considerably more than 55 minutes of conventional engineering. Including tonight’s earlier Docker, source-governance, filesystem, checkout, and build-design work, the **40–75 professional-hour estimate remains reasonable**, and may now be slightly conservative.

## New-chat handoff

:::writing{variant="document" id="41863"}
# blAIne AzerothCore Development Project — Handoff After Clean Baseline Image Build

## Purpose of this handoff

Continue the governed blAIne AzerothCore project in a new chat.

The July 14–15, 2026 session established:

1. Rootless Docker and Docker Buildx.
2. Internet-access and trust-boundary architecture.
3. Official AzerothCore source acquisition and exact source pinning.
4. A faithful independent ext4 source checkout.
5. A successful clean, unmodified AzerothCore server and extractor image build.

The next major milestone is the separately governed acquisition and preservation of a clean ChromieCraft WoW 3.3.5a client.

---

## Authoritative governance repository

Local root:

`/run/media/deck/blAIneXPLAT/azerothcore/`

Remote:

`git@github.com:blainesmith33/blaine-azerothcore.git`

Branch:

`main`

Current final commit:

`fe8b078de121c48bf450817aac6eed210f444fc6`

Commit:

`Record clean AzerothCore image validation`

Previous build commit:

`a3d8ec9b1321a0b7017972d1ec98d416ef1582af`

Commit:

`Build clean AzerothCore baseline images`

Final verified state:

- Local `HEAD`: `fe8b078de121c48bf450817aac6eed210f444fc6`
- Local `origin/main`: same
- Remote `refs/heads/main`: same
- Working tree: clean
- Branch status: `## main...origin/main`
- Lifecycle: `S0 — Proposed`

Do not assume these remain current. Verify all refs and repository cleanliness at the beginning of the next operation.

---

## Portable-drive policy

The portable project drive contains project-governance records and the verified upstream object repository.

Portable project material:

`/run/media/deck/blAIneXPLAT/azerothcore/`

Do not place personal data, credentials, application profiles, browser state, recovery files, or unrelated material on the portable project drive.

Credentials and application-specific state belong on internal storage.

Large client artifacts may be project-related, but their final physical storage location must be explicitly decided based on:

- required filesystem semantics;
- portability;
- available capacity;
- client patching and preservation model;
- extraction-tool compatibility;
- restricted-asset handling.

Do not assume Git eligibility. WoW client files must never be committed to the governance repository.

---

## Docker and Buildx state

Docker:

- Engine client/server: `29.6.1`
- Rootless Docker
- Active context: `rootless`
- Endpoint: `unix:///run/user/1000/docker.sock`
- RootlessKit: `3.0.1`
- Storage driver: `fuse-overlayfs`
- Docker data root: `/home/deck/.local/share/docker`
- Docker storage is on internal ext4.
- Rootful Docker service and socket remain absent.
- Docker daemon and CLI configuration remained unchanged.

Docker Compose:

- Version: `v5.3.1`
- Installed
- Not used for the clean baseline build

Docker Buildx:

- Version: `v0.35.0`
- Plugin path:
  `/home/deck/.docker/cli-plugins/docker-buildx`
- Builder: context-derived `rootless`
- Driver: `docker`
- BuildKit: `v0.31.1`
- Plugin checksum:
  `d41ece72044243b4f58b343441ae37446d9c29a7d6b5e11c61847bbcf8f7dfda`

The builder entry named `default` still points to the intentionally absent rootful socket. This is expected and must not be repaired by enabling rootful Docker or creating another builder.

BuildKit cache after the baseline build:

- Total: approximately `7.431 GB`
- Reclaimable: approximately `7.431 GB`
- Cache intentionally retained
- No prune performed

Do not broadly prune Docker or BuildKit state.

---

## Internet and network architecture

ADR-0012 establishes:

- Internet access for authorized players is a required future capability.
- Public gameplay and private management are separate trust domains.
- blAIne Realm Control remote access must be authenticated, encrypted, brokered, authorized, logged, and auditable.
- Docker socket, raw databases, host root, backups, secret stores, unrestricted management commands, internal brokers, and sensitive unauthenticated metrics may never be directly public.
- No final ingress technology has been selected.
- No AzerothCore port is currently approved for exposure.
- Exact ports remain subordinate to pinned configuration and later deployment manifests.

Exposure classes:

- `NET-HOST-LOCAL`
- `NET-PRIVATE-INTERNAL`
- `NET-LAN-RESTRICTED`
- `NET-REMOTE-AUTHENTICATED`
- `NET-PUBLIC-GAME`
- `NET-PUBLIC-WEB`
- `NET-PROHIBITED-DIRECT`

The unresolved rootless `pasta` listener representation issue remains relevant only to future host-local and network validation. It does not prove public exposure.

---

## Official AzerothCore source

Source identifier:

`SRC-ACORE-WOTLK-001`

Official upstream:

`https://github.com/azerothcore/azerothcore-wotlk.git`

Branch strategy:

- Full-history
- Single-branch `master`

Pinned commit:

`34a8bd6655c02448d3da6195dcd00647f634dde3`

Pinned tree:

`25ad25f5fb8e119f68fef69b080934f1182ad8d6`

Parent commit:

`f8b4e180a5d9f9fe4e50d7d6af0bcdaeeec1bd98`

Deterministic archive SHA-256:

`26375e7744b7b767c628c3bbaba159e919b04947b647e0dfc7ba5bc77d2556b1`

Dockerfile SHA-256:

`5a43e93dd29b10efdf09807517aa782ba7256ce1870039b1a2f94bbcf33c7b6e`

License:

- Root GNU GPL version 2 text
- Bundled dependency licenses also exist

Portable object repository:

`/run/media/deck/blAIneXPLAT/azerothcore/linux/upstream/azerothcore-wotlk/`

This is a verified, full-history, no-checkout Git object repository.

It remains no-checkout because exFAT cannot faithfully create this required source symlink:

`.claude/skills/generate-pr-description`
→ `../../.agents/skills/generate-pr-description`

The portable object repository is ignored by the parent governance repository and must never be vendored or staged.

---

## Faithful internal source checkout

Checkout identifier:

`CHK-ACORE-WOTLK-001`

Path:

`/home/deck/.local/share/blAIne/azerothcore/checkouts/SRC-ACORE-WOTLK-001/`

Properties:

- Independent clone created with `git clone --no-local`
- Full history
- Single-branch `master`
- Official upstream origin
- Detached `HEAD` at the approved pin
- Exact approved tree
- Clean working tree
- Self-contained `.git` directory
- No alternates
- No hardlink dependency
- No partial/promisor state
- No linked-worktree pointer
- Required symbolic link preserved
- All 42 executable modes preserved
- 10,011 tracked paths represented
- No custom module added
- Approximately 2.2 GiB total
- Internal ext4
- More than 1.1 TiB free remained after checkout creation

Structural build-context prerequisite classification:

`STRUCTURAL BUILD-CONTEXT PREREQUISITES PASS`

Do not modify this checkout. It is the immutable clean baseline.

Custom work must use a separately governed branch, module, fork, checkout, or repository.

---

## Clean baseline image build

Build identifier:

`BLD-ACORE-WOTLK-001`

Evidence root:

`/home/deck/.local/share/blAIne/azerothcore/build-evidence/BLD-ACORE-WOTLK-001/`

Evidence state:

- 71 files
- 576,475 bytes
- 70 files covered by the evidence checksum manifest
- Evidence checksum-manifest SHA-256:
  `ffac7c4bbf01a3b26dd58d08150627a831ed71ecb64cf10c3712352d0878cb25`
- Checksum verification passed.
- Secret, private-network, binary-payload, source-archive, image-export, and restricted-payload scans passed.

Ubuntu base:

`docker.io/library/ubuntu:24.04`

Pinned OCI index:

`sha256:4fbb8e6a8395de5a7550b33509421a2bafbc0aab6c06ba2cef9ebffbc7092d90`

Linux AMD64 manifest:

`sha256:52df9b1ee71626e0088f7d400d5c6b5f7bb916f8f0c82b474289a4ece6cf3faf`

Reproducibility classification:

- Source identity pinned
- Source tree pinned
- Dockerfile pinned
- Ubuntu base pinned
- Build arguments recorded
- Ubuntu packages recorded at acquisition time
- Not fully hermetic because Ubuntu package repositories are mutable

Observed acquisition endpoints were limited to:

- Official Docker Hub Ubuntu image resolution
- `archive.ubuntu.com`
- `security.ubuntu.com`

No ChromieCraft, client-data, module, MySQL, database-service, or unrelated acquisition occurred.

---

## Final local images

Exactly four approved images exist.

### Authserver

Tag:

`blaine-azerothcore-authserver:src-34a8bd6655c0-clean`

Image ID:

`sha256:a4c91cbe31056ec7d8250af5016fc0e80e8fb5d595a7c3931ef388d89fabc4b8`

Size:

`231,143,651 bytes`

User:

`acore`

Command:

`authserver`

Binary SHA-256:

`f209c79658d754b217a54271b1dbc9edf308a5889c12cc222b8cad17c80f0892`

### Worldserver

Tag:

`blaine-azerothcore-worldserver:src-34a8bd6655c0-clean`

Image ID:

`sha256:0ff979e8b64792e5e5e9a36b6a87eb6f0e91b7ab993996d2f4639c0722ec6ac4`

Size:

`534,238,211 bytes`

User:

`acore`

Command:

`worldserver`

Binary SHA-256:

`ff9becd8641591e4f0f1b8ea2b64312d6e6052b26f3cef4666a47edb86a7c05f`

### Database import tooling

Tag:

`blaine-azerothcore-db-import:src-34a8bd6655c0-clean`

Image ID:

`sha256:03369d90c91e85e6f34970affd3b060dbe3122d4317c185bd7a6f169952fd4aa`

Size:

`1,073,804,146 bytes`

User:

`acore`

Command:

`/azerothcore/env/dist/bin/dbimport`

Binary SHA-256:

`4a97c24c3ec9d3ed8fc41694c0227795957c204d5cc7d9257e38e631ee768a71`

The image contains 7,355 source-controlled SQL files.

No database was created, connected, initialized, imported, or migrated.

### Extraction tools

Tag:

`blaine-azerothcore-tools:src-34a8bd6655c0-clean`

Image ID:

`sha256:07791f43c38a593e419f559643501d339fdaebb26d46b9fd205e6eef07891bc3`

Size:

`246,642,211 bytes`

User:

`acore`

Default command:

None

Tool hashes:

- `map_extractor`:
  `5b1a212cd0d7b4d34c696f1cbe9ea7c3fd7548e0462235b3ca3ac144f7760680`
- `mmaps_generator`:
  `776255ff8769386e3113044e105d5d05637fb55e5b3137a88d3dff25bc108188`
- `vmap4_assembler`:
  `3907bcfe3caf910594f229278add0483effa27207e5e187317d08272c579a5aa`
- `vmap4_extractor`:
  `56bd4b36b72bbb1441775eccbfc6a84b4e0354c74ca5160ac242e9c664930cb4`

All seven compiled binaries are:

- regular executable files;
- mode `0755`;
- Linux AMD64 ELF64 PIE;
- nonzero size;
- free of unresolved runtime-library dependencies.

None was executed.

All four images contain a 114-row package/version manifest with SHA-256:

`dd4bba3197563ab59ed7289931085d6d918f053704f34ceeac8e87ce88902de5`

All four images:

- remain local;
- were not pushed;
- use the `acore` user;
- carry the governed source/build labels;
- expose no image port.

---

## Build containment result

The build completed without:

- ChromieCraft acquisition
- WoW client acquisition
- Pre-extracted AzerothCore client data
- DBC extraction
- Map extraction
- VMap extraction
- MMap extraction
- Camera extraction
- Client-data image
- MySQL image
- Database container
- Database volume
- Database initialization or import
- Authserver execution
- Worldserver execution
- DB importer execution
- Extractor execution
- Compose build, up, or run
- Container remaining
- Volume remaining
- Non-default operation network
- Registry authentication
- Image push
- Published port
- Host listener change
- Privileged helper
- QEMU or `binfmt_misc`
- Source modification
- Custom module

Final visible runtime state:

- Four approved images
- Zero containers
- Zero volumes
- Only default Docker networks
- No AzerothCore process
- No new listener

---

## Governance files created for the build

Created:

- `records/decisions/ADR-0016-clean-unmodified-azerothcore-baseline-image-build.md`
- `docs/build/azerothcore-clean-baseline-image-build-management.md`
- `manifests/builds/BLD-ACORE-WOTLK-001.md`
- `records/executions/RUN-0016-build-clean-unmodified-azerothcore-baseline-images.md`
- `records/validations/VAL-0016-clean-unmodified-azerothcore-baseline-image-build-validation.md`

Updated:

- `.gitignore`
- `README.md`
- `docs/requirements/server-build-sequence-requirements.md`

No historical RUN or VAL record was rewritten.

---

## Important warnings retained

1. The unused Buildx builder entry named `default` still targets the absent rootful Docker socket. This is expected.
2. Rootless Docker retains previously observed cgroup limitations for some cpuset and I/O controls.
3. Ubuntu package repositories are mutable; the build is not fully hermetic.
4. BuildKit cache is substantial and intentionally retained.
5. The compiled binaries passed static and dependency validation but have not been operationally executed.
6. Database behavior, server startup, gameplay, client compatibility, extraction correctness, and networking remain unvalidated.

---

## Correct first operation tomorrow

Acquire and govern the official ChromieCraft clean WoW 3.3.5a client as a separate client artifact.

Proposed client identifier:

`CLT-CHROMIECRAFT-001`

Before downloading, the new chat must verify current official ChromieCraft download information from official ChromieCraft sources because links, package names, mirrors, and hashes may change.

The acquisition operation should:

1. Verify the governance repository remains clean and synchronized.
2. Verify the four baseline images and source checkout remain intact.
3. Identify the official clean ChromieCraft 3.3.5a client package.
4. Distinguish the base client from optional HD patches, addons, launcher components, or updates.
5. Select and approve a physical storage location.
6. Download only the approved base client package.
7. Preserve the original downloaded archive unchanged.
8. Record:
   - official page;
   - resolved download source;
   - filename;
   - package size;
   - timestamps;
   - SHA-256;
   - archive structure;
   - client executable identity;
   - client build/version evidence;
   - included configuration;
   - realmlist state;
   - optional components;
   - file counts and sizes.
9. Scan the archive safely without launching the client.
10. Extract a protected clean client copy.
11. Do not modify the protected original client.
12. Do not install optional HD patches into the protected clean baseline.
13. Do not run the WoW client.
14. Do not execute the AzerothCore extractors.
15. Do not generate DBC, Maps, VMaps, MMaps, or Camera files.
16. Do not initialize databases.
17. Do not start authserver or worldserver.
18. Do not publish ports.
19. Commit and push governance records only.

The following operation after client acquisition should create a separately governed working derivative or extraction input and run the validated extractor tools against it.

Do not combine ChromieCraft acquisition and client-data extraction into one operation.

---

## Tomorrow’s intended sequence

1. Acquire and govern `CLT-CHROMIECRAFT-001`.
2. Preserve an immutable clean-client baseline.
3. Create an approved extraction input or derivative if needed.
4. Execute the validated AzerothCore extractor tools in a separately governed operation.
5. Record generated:
   - DBCs;
   - Maps;
   - VMaps;
   - MMaps;
   - Camera data if required.
6. Validate extraction completeness and provenance.
7. Design database initialization and secret handling.
8. Initialize the clean database baseline.
9. Configure authserver and worldserver without public exposure.
10. Start and validate host-local services.
11. Configure a matching protected client derivative.
12. Validate local client connectivity.
13. Continue later LAN, internet-ingress, and blAIne Realm Control milestones.

---

## Starting instruction for the next chat

Continue the blAIne AzerothCore Development Project from this handoff.

First verify the governance repository, source checkout, Docker runtime, Buildx builder, four baseline images, build evidence, and final commit. Then design one bounded Codex operation to acquire and govern the official clean ChromieCraft WoW 3.3.5a client as `CLT-CHROMIECRAFT-001`.

Do not download anything until current official ChromieCraft package details, download source, package composition, and storage boundary have been verified.

Do not combine client acquisition with extractor execution, server-data generation, database initialization, server startup, or network exposure.
:::

This closes the session with the source, toolchain, checkout, compiled images, evidence, and governance repository all in validated states.
