# Sufficient to continue

- Conversation ID: `6a5734f9-26c4-83e8-ae68-356890fccdda`
- Exported: 2026-08-25T22:17:45.049Z
- Scope: human-visible user/assistant messages on the active conversation branch
- Raw source: matching .raw.json archive serialized from the same page-resident conversation object

---

## User

Ok, I'm not sure if this was the last chat that we were working on the azerothcore stuff. but drives have changed. incorrect parameters have been implemented for what I wanted to do. and we need to make sure all the drives are being used for the correct reasons. the first thing I want to do is use codex to scan the drives and we'll figure out what the status is

## Assistant

That is the correct first operation. The previous AzerothCore handoff contains paths and storage assumptions that are now **historical evidence, not current authority**. We should establish the actual physical-device, filesystem, mount, and project-data state before changing anything.

Paste this into Codex:

:::writing{variant="document" id="73184"}
We need perform a strictly read-only storage and project-state survey before any further blAIne or AzerothCore work.

Context:

Previous AzerothCore records referenced paths including:

- `/run/media/deck/blAIneXPLAT/azerothcore/`
- `/home/deck/.local/share/blAIne/azerothcore/`
- `/run/media/deck/blAIne-476GB-SAM/blAIne/`

Drive assignments, mount paths, labels, and intended storage roles have since changed. Some previous parameters may no longer match the user’s intended architecture.

Treat every previous path, label, mount point, and storage-role assignment as unverified historical information.

## Absolute operation boundary

This operation is inspection only.

Do not:

- create, modify, rename, move, copy, delete, or touch any file;
- mount, remount, unmount, eject, unlock, format, partition, resize, repair, or relabel any device;
- run filesystem repair or consistency-modification tools;
- run `fsck`, `btrfs check --repair`, `xfs_repair`, `ntfsfix`, or similar tools;
- modify `/etc/fstab`, udev rules, systemd units, Docker configuration, Git configuration, permissions, ownership, ACLs, or extended attributes;
- start or stop Docker, containers, databases, AzerothCore services, or other services;
- prune Docker images, containers, volumes, networks, or caches;
- run AzerothCore binaries or extractors;
- launch any WoW client;
- use commands that update file access times when a non-mutating alternative exists;
- install packages;
- use destructive SMART tests;
- assume that a disk label uniquely identifies a physical device.

Privilege escalation may be used only when necessary for read-only device metadata or SMART inspection. Before any privileged command, display the exact command and explain why privilege is required.

If any command might modify state, do not run it.

## Objective

Produce a complete factual inventory showing:

1. Every physical storage device.
2. Every partition and filesystem.
3. Current mount points and mount options.
4. Stable device identifiers.
5. Which physical device backs each relevant path.
6. Where all blAIne, professional-services-framework, AzerothCore, WoW client, Docker, Git, and build-evidence material currently resides.
7. Whether duplicate, partial, abandoned, misplaced, or unexpectedly large project copies exist.
8. Which filesystems support the semantics required by each workload.
9. Current free-space and capacity constraints.
10. Any contradictions between observed storage placement and the intended separation between project data, runtime data, personal data, credentials, and large restricted artifacts.

Do not remediate anything. Stop after the report.

## Phase 1 — Identify the machine and physical devices

Record:

- hostname;
- current user;
- kernel;
- operating system;
- current date and timezone;
- root filesystem source;
- `/home` filesystem source if separate;
- current working directory.

Run read-only device inventory commands equivalent to:

```bash
hostnamectl
uname -a
cat /etc/os-release
date --iso-8601=seconds
findmnt -no SOURCE,FSTYPE,OPTIONS /
findmnt -no SOURCE,FSTYPE,OPTIONS /home 2>/dev/null || true
lsblk -b -e 7 -o NAME,KNAME,PATH,TYPE,SIZE,VENDOR,MODEL,SERIAL,WWN,TRAN,RM,HOTPLUG,RO,ROTA,FSTYPE,FSVER,LABEL,PARTLABEL,UUID,PARTUUID,MOUNTPOINTS
findmnt --real --output TARGET,SOURCE,FSTYPE,OPTIONS
df -B1 -T
```

Where available, collect read-only metadata using:

```bash
blkid
udevadm info --query=property --name=<device>
```

For each physical disk, identify it primarily through:

- kernel path;
- vendor and model;
- serial number;
- WWN where present;
- transport;
- total capacity.

Do not rely on `/dev/sdX` names alone because those can change between boots.

## Phase 2 — Read-only health and topology checks

Determine whether each device is:

- internal NVMe;
- internal SATA;
- USB-attached SATA/NVMe;
- removable flash;
- another device class.

If `smartctl` is already installed, run only passive read-only SMART information commands such as:

```bash
smartctl --info --health --attributes <device>
```

Do not start short, long, conveyance, or destructive tests.

If SMART data cannot be read without installing software, record that it was unavailable and continue.

Report any immediately visible indicators such as:

- failing health status;
- critical warnings;
- media errors;
- reallocated sectors;
- unsafe shutdown counts;
- extreme temperatures;
- read-only device state.

Do not diagnose or repair beyond reporting the observed fields.

## Phase 3 — Resolve relevant paths to physical devices

For every existing path below, record:

- whether it exists;
- canonical path;
- filesystem source;
- filesystem type;
- mount point;
- mount options;
- physical disk and partition;
- total size;
- used space;
- available space;
- apparent directory size.

Check at minimum:

```text
/run/media/deck/
/mnt/
/media/
/home/deck/
/home/deck/.local/share/docker/
/home/deck/.local/share/blAIne/
/home/deck/.docker/
/run/media/deck/blAIneXPLAT/
/run/media/deck/blAIne-476GB-SAM/
/run/media/deck/blAIne-476GB-SAM/blAIne/
/run/media/deck/blAIneXPLAT/azerothcore/
```

Use tools such as:

```bash
findmnt -T <path>
df -B1 -T <path>
du -x -s -B1 <path>
readlink -f <path>
```

Do not cross filesystem boundaries during size scans unless explicitly reporting each mounted filesystem separately.

Avoid recursively scanning pseudo-filesystems such as `/proc`, `/sys`, `/dev`, and `/run` except for known mounted project paths under `/run/media`.

## Phase 4 — Locate project and runtime material

Search mounted, user-accessible filesystems for directories and repositories whose names or contents indicate:

- `blAIne`;
- `professional-services-framework`;
- `blaine-azerothcore`;
- `azerothcore`;
- `azerothcore-wotlk`;
- `ChromieCraft`;
- WoW or World of Warcraft client material;
- `BLD-ACORE-WOTLK-001`;
- `CLT-CHROMIECRAFT-001`;
- build evidence;
- extractor output;
- DBC;
- Maps;
- VMaps;
- MMaps;
- Camera data;
- Docker data roots;
- Git repositories;
- server configuration;
- database files or volumes;
- client archives;
- extracted clients.

Perform this carefully and read-only.

Prefer bounded searches of plausible roots over an unrestricted scan of the entire OS. Exclude pseudo-filesystems and Docker overlay internals from generic searches unless inspecting Docker’s configured data root.

Candidate search roots include:

```text
/home/deck
/run/media/deck
/mnt
/media
```

Use filename and directory-name searches first. Do not read personal document contents merely because they match a broad word such as “wow.”

For each relevant result, report:

- canonical path;
- owning filesystem and physical device;
- apparent size;
- last modification timestamp;
- whether it appears complete, partial, archived, duplicated, or abandoned;
- whether it is a Git repository;
- whether it contains large binaries, client data, source code, evidence, configuration, or runtime state.

Do not calculate hashes for every large file. Hash only small governance manifests or specifically relevant identity files where hashing is inexpensive and useful.

## Phase 5 — Inspect Git repositories without changing them

For each discovered relevant Git repository, collect only read-only status:

```bash
git -C <repo> rev-parse --show-toplevel
git -C <repo> status --short --branch
git -C <repo> rev-parse HEAD
git -C <repo> remote -v
git -C <repo> worktree list --porcelain
git -C <repo> count-objects -vH
git -C <repo> config --get core.repositoryformatversion
git -C <repo> config --get extensions.objectformat
git -C <repo> config --get remote.origin.promisor
git -C <repo> config --get extensions.partialClone
```

Also inspect, without modifying:

- whether `.git` is a directory or pointer file;
- whether Git alternates exist;
- whether the repository uses linked worktrees;
- whether it depends on an external object store;
- whether the working tree is clean;
- branch and detached-HEAD state;
- local versus remote tracking state, without fetching.

Do not run `git fetch`, `git pull`, `git gc`, `git maintenance`, `git clean`, `git reset`, or any command that alters repository state.

## Phase 6 — Inspect Docker placement and AzerothCore assets

Without starting or stopping Docker, determine whether a Docker daemon is currently available.

If available, collect read-only information:

```bash
docker context show
docker context ls
docker info
docker system df -v
docker image ls --digests --no-trunc
docker container ls -a --no-trunc
docker volume ls
docker network ls
docker buildx version
docker buildx ls
```

Record:

- Docker context;
- daemon endpoint;
- rootless or rootful state;
- Docker data root;
- backing filesystem;
- storage driver;
- image inventory;
- container inventory;
- volume inventory;
- BuildKit/cache size;
- whether the four previously governed AzerothCore images remain present;
- whether any unexpected AzerothCore or database resources exist.

The expected historical image identities were:

```text
blaine-azerothcore-authserver:src-34a8bd6655c0-clean
blaine-azerothcore-worldserver:src-34a8bd6655c0-clean
blaine-azerothcore-db-import:src-34a8bd6655c0-clean
blaine-azerothcore-tools:src-34a8bd6655c0-clean
```

Treat these as expected historical references, not proof of current validity.

Do not inspect container filesystems by launching containers.

If Docker is unavailable, report the exact error and continue without changing services.

## Phase 7 — Filesystem suitability assessment

For each filesystem that currently contains or may contain relevant project material, assess its suitability for:

- governance repositories and source code;
- Git working trees;
- immutable downloaded archives;
- extracted WoW clients;
- AzerothCore extractor input;
- extracted DBC/Map/VMap/MMap data;
- Docker data roots;
- databases;
- build caches;
- personal data;
- credentials and application profiles;
- portable interchange.

Base the assessment on observed filesystem type and mount options.

Explicitly note limitations involving:

- symbolic links;
- executable permission bits;
- Unix ownership;
- case sensitivity;
- hard links;
- file locking;
- sparse files;
- extended attributes;
- ACLs;
- maximum filename or path constraints;
- portability across Linux and Windows.

Do not change filesystem type or mount options.

## Phase 8 — Detect probable misplacement and duplication

Identify, without correcting:

- project material on internal storage that may have been intended to be portable;
- personal data or credentials on portable project drives;
- Docker data on removable or unsuitable filesystems;
- Git working trees on filesystems that cannot preserve required semantics;
- multiple AzerothCore source checkouts;
- multiple governance repositories;
- multiple WoW client archives or extracted clients;
- partial transfers;
- empty placeholder directories;
- stale mount-point directories that are not currently mounted;
- broken symlinks;
- paths that refer to a different physical drive than their labels imply;
- unexpectedly large directories;
- directories whose names suggest one disk but are mounted from another disk.

Do not declare a copy obsolete solely because it is older. Report evidence and uncertainty.

## Final report format

Produce one structured report with these sections:

1. **Executive status**
   - What physical drives exist.
   - What is mounted.
   - Where the principal blAIne and AzerothCore assets currently reside.
   - Whether any immediate health or capacity concern is visible.

2. **Physical-device inventory**
   - Stable identity, capacity, transport, partitions, filesystems, labels, and mounts.

3. **Mount and filesystem map**
   - Mount point → partition → physical disk.
   - Include filesystem type and key mount options.

4. **Relevant-path resolution**
   - Each known historical and current path, whether it exists, and which physical device backs it.

5. **Project-data inventory**
   - Repositories, checkouts, build evidence, Docker state, client material, extracted data, databases, and large archives.

6. **Git repository state**
   - Repository path, HEAD, branch state, remotes, cleanliness, and external-object dependencies.

7. **Docker and AzerothCore runtime state**
   - Data root, images, containers, volumes, networks, and caches.

8. **Potential duplicates, partial copies, and misplaced material**
   - Clearly separate confirmed facts from probable interpretations.

9. **Filesystem suitability matrix**
   - Governance/source, Docker, database, client archive, extracted client, extractor output, personal data, and portable interchange.

10. **Contradictions with prior assumptions**
    - Identify every observed fact that conflicts with the old handoff or historical storage model.

11. **Unknowns**
    - Anything that could not be verified read-only.

12. **Recommended next decision**
    - State only the next decision that should be made.
    - Do not perform remediation.
    - Do not propose moving files until the physical-device map and intended role of each drive have been reviewed by the user.

At the end, explicitly confirm:

- no files were changed;
- no devices were mounted, unmounted, formatted, repaired, resized, or relabeled;
- no services were changed;
- no containers or AzerothCore binaries were run;
- no data was moved or deleted.
:::

The resulting report should become the new storage baseline. We should not reuse the earlier drive assignments until each historical path is mapped to a specific device serial and filesystem.

## User

how about you let "ME" tell "YOU"what "I" want done

## Assistant

You’re right. I overstepped and replaced your intended process with my own.

Tell me the exact first scan you want Codex to perform. I’ll help with only that scope and won’t add requirements you didn’t ask for.

## User

first of all, I want you to understand what has already happened. that you DON'T know about, and what my intended process is. 

I ended up swapping out the hard drive in this steam deck from a 1TB to my 2TB. then I was GOING to use that 1TB for a portable cross platform drive "/run/media/deck/blAIneXPLAT/", but decided I want to use it for a Windows installation. then I have "/run/media/deck/blAIne-476GB-SAM/" which is my portable ext4 formatted portable database. and then I want to have "/run/media/deck/TOSH1T_ARC/" 1TB drive reformatted with the file extension that will allow me to transfer things back and forth from windows to ext4. you clearly didn't understand this the first time. I only have 3 removable drives attached right now.

## Assistant

The user's current storage architecture is:
- The Steam Deck internal drive was upgraded from 1 TB to 2 TB.
- The removed 1 TB drive was initially intended for `/run/media/deck/blAIneXPLAT/` as a portable cross-platform drive, but the user changed plans and now wants that drive used for a Windows installation.
- `/run/media/deck/blAIne-476GB-SAM/` is a portable ext4-formatted drive intended to hold the portable blAIne database/project data.
- `/run/media/deck/TOSH1T_ARC/` is a 1 TB removable drive that the user wants reformatted to a filesystem usable for transferring files between Windows and Linux/ext4 systems.
- At present, exactly three removable drives are attached.
Do not infer additional drive roles or propose scans/remediation until the user defines the intended process.

## Assistant

Understood. The current situation is:

1. **Steam Deck internal storage**
   - You replaced the original **1 TB internal drive** with a **2 TB internal drive**.
   - The Steam Deck now runs from the 2 TB drive.

2. **Former 1 TB Steam Deck drive**
   - You originally planned to use it as the portable cross-platform drive mounted at:
     `/run/media/deck/blAIneXPLAT/`
   - You changed that plan.
   - You now intend to use this 1 TB drive for a **Windows installation**.
   - Therefore, the old `blAIneXPLAT` role is no longer authoritative.

3. **476 GB Samsung portable drive**
   - Mounted at:
     `/run/media/deck/blAIne-476GB-SAM/`
   - Formatted as **ext4**.
   - Intended to be your **portable blAIne database/project drive**.

4. **1 TB Toshiba archive/transfer drive**
   - Mounted at:
     `/run/media/deck/TOSH1T_ARC/`
   - You want this reformatted to a **cross-platform filesystem** that supports transferring files between Windows and Linux/ext4 systems.

5. **Current physical situation**
   - Exactly **three removable drives** are attached right now:
     - the former 1 TB Steam Deck drive intended for Windows;
     - the 476 GB Samsung ext4 portable database drive;
     - the 1 TB Toshiba drive intended for cross-platform transfers.

I will not assume which data belongs where, what should be reformatted, or what Codex should scan until you explain your intended process.

## User

so the order I want to have codex work on this is to format the toshiba drive for the xplat drive, it can use the same name the other drive is, or the other drive should be renamed if needed. but I want everything on the current xplat drive to be moved to the new xplat drive, THEN I want to figure out where ALL the azerothcore stuff is and make sure it's all centralized

## Assistant

The user's intended storage migration order is:
1. Reformat `/run/media/deck/TOSH1T_ARC/` as the new cross-platform transfer drive.
2. The new drive may take the existing `blAIneXPLAT` name; if necessary, the old drive currently using that name should be renamed.
3. Move everything from the current XPLAT drive to the newly formatted Toshiba XPLAT drive.
4. Only after the migration is complete and verified, locate all AzerothCore-related material across all drives and centralize it in the correct storage location.
The user wants Codex to follow this order and does not want unrelated scanning/remediation added ahead of it.

## Assistant

Understood. The intended sequence is now:

1. **Identify the three removable drives by physical identity**
   - Confirm the Toshiba 1 TB drive.
   - Confirm the current `blAIneXPLAT` drive.
   - Confirm the 476 GB Samsung ext4 drive.
   - Do not rely on mount names alone.

2. **Reformat the Toshiba drive as the new cross-platform drive**
   - It becomes the new XPLAT drive.
   - It can take the existing `blAIneXPLAT` label.
   - The old drive can be renamed as needed to avoid duplicate labels and prepare it for Windows.

3. **Move everything from the current XPLAT drive to the Toshiba**
   - Preserve the full directory structure.
   - Verify the transfer before treating it as complete.
   - Do not erase or repurpose the old XPLAT drive until the copy has been validated.

4. **Then locate all AzerothCore material**
   - Search the internal 2 TB drive and all three removable drives.
   - Identify repositories, source checkouts, Docker data, build evidence, client files, extractor output, databases, and partial copies.

5. **Centralize AzerothCore**
   - Decide which data belongs on the Samsung ext4 project/database drive, which belongs internally, and which belongs on the cross-platform Toshiba.
   - Move only after the inventory is complete.

The first Codex operation should therefore be limited to **identifying the exact physical drives and preparing a safe Toshiba-format-and-migration plan**. It should not begin the AzerothCore search yet, and it should not format anything until it proves which device is the Toshiba and which device currently contains the XPLAT data.

## User

do it

## Assistant

Use this as the next Codex instruction:

:::writing{variant="document" id="48217"}
We need establish the exact storage-device state before performing the planned XPLAT migration.

## Current intended storage architecture

The Steam Deck internal drive was upgraded from 1 TB to 2 TB.

Exactly three removable drives are currently attached:

1. The former 1 TB Steam Deck drive
   - Currently associated with `/run/media/deck/blAIneXPLAT/`
   - It was originally intended as the cross-platform drive.
   - That plan changed.
   - It is now intended for a future Windows installation.

2. The approximately 476 GB Samsung drive
   - Mounted at `/run/media/deck/blAIne-476GB-SAM/`
   - Formatted as ext4.
   - Intended as the portable blAIne project/database drive.

3. The 1 TB Toshiba drive
   - Currently associated with `/run/media/deck/TOSH1T_ARC/`
   - Intended to become the new cross-platform transfer drive.
   - It will ultimately be reformatted and may take the `blAIneXPLAT` label.

## Required order of work

The intended sequence is:

1. Identify all three removable drives by physical identity.
2. Prove which device is the Toshiba.
3. Prove which device currently contains the existing XPLAT data.
4. Determine the exact contents and size of the current XPLAT drive.
5. Determine whether the Toshiba has sufficient usable capacity.
6. Prepare the exact format, naming, and migration plan.
7. Stop for explicit user approval.
8. Only after approval:
   - reformat the Toshiba as the new cross-platform drive;
   - assign the appropriate XPLAT label;
   - move or copy everything from the current XPLAT drive;
   - verify the migration;
   - preserve the old drive until verification is complete.
9. After the XPLAT migration is complete, perform a separate operation to locate and centralize all AzerothCore material.

This operation covers only steps 1 through 7.

## Absolute boundary for this operation

This is a read-only identification and planning operation.

Do not:

- format any drive;
- create or delete partitions;
- change filesystem labels;
- rename mount points;
- mount, unmount, remount, or eject devices;
- move, copy, rename, delete, or modify files;
- change ownership, permissions, ACLs, or extended attributes;
- modify `/etc/fstab`, udev rules, systemd configuration, or automount settings;
- install packages;
- run repair utilities;
- start any filesystem check that may modify data;
- alter Docker, Git, AzerothCore, or Windows-related state;
- begin the AzerothCore inventory;
- assume mount names identify the correct physical devices.

Do not perform any write operation.

## Identification requirements

Identify the Steam Deck internal drive and all three removable drives using:

- device path;
- vendor;
- model;
- serial number;
- WWN where available;
- transport type;
- capacity in bytes;
- partition layout;
- filesystem type;
- filesystem label;
- partition label;
- UUID;
- PARTUUID;
- current mount point;
- read-only state;
- removable/hotplug state.

Run read-only commands equivalent to:

```bash
set -u

printf '\n== Identity ==\n'
id
hostname
date --iso-8601=seconds
uname -a

printf '\n== Block devices ==\n'
lsblk -b -e 7 -o \
NAME,KNAME,PATH,TYPE,SIZE,VENDOR,MODEL,SERIAL,WWN,TRAN,RM,HOTPLUG,RO,ROTA,FSTYPE,FSVER,LABEL,PARTLABEL,UUID,PARTUUID,MOUNTPOINTS

printf '\n== Filesystem identifiers ==\n'
blkid 2>&1 || true

printf '\n== Mount map ==\n'
findmnt --real --output TARGET,SOURCE,FSTYPE,OPTIONS

printf '\n== Capacity ==\n'
df -B1 -T
```

For each removable disk, also collect read-only udev properties:

```bash
udevadm info --query=property --name=/dev/<disk>
```

Use privilege escalation only if necessary for read-only metadata. Show the exact command before running it.

## Resolve the three known mount paths

For each path below:

```text
/run/media/deck/blAIneXPLAT/
/run/media/deck/blAIne-476GB-SAM/
/run/media/deck/TOSH1T_ARC/
```

Report:

- whether it exists;
- whether it is currently a mount point;
- canonical path;
- backing partition;
- backing physical disk;
- vendor, model, and serial of that disk;
- filesystem type;
- filesystem label;
- mount options;
- total capacity;
- used capacity;
- free capacity.

Use read-only commands such as:

```bash
readlink -f <path>
findmnt -T <path>
df -B1 -T <path>
```

Explicitly distinguish:

- a real mounted filesystem;
- an empty stale mount-point directory;
- an unavailable historical path.

## Inspect the current XPLAT contents

Inspect only the filesystem currently mounted at:

```text
/run/media/deck/blAIneXPLAT/
```

Do not inspect unrelated personal file contents.

Report:

- total apparent data size;
- total file count;
- total directory count;
- top-level entries;
- size of each top-level entry;
- largest directories;
- largest individual files;
- symbolic links;
- broken symbolic links;
- hard links where identifiable;
- filenames that may be incompatible with Windows;
- paths that differ only by letter case;
- files using Unix permission or ownership semantics that may not survive a cross-platform filesystem unchanged;
- sparse files;
- special files, sockets, FIFOs, or device nodes;
- Git repositories;
- whether the filesystem contains project data, credentials, application profiles, Docker data, databases, source code, archives, or other special material.

Do not follow symbolic links outside the mounted XPLAT filesystem.

Suggested read-only commands include:

```bash
du -x -s -B1 /run/media/deck/blAIneXPLAT/
find /run/media/deck/blAIneXPLAT/ -xdev -type f -printf '.' | wc -c
find /run/media/deck/blAIneXPLAT/ -xdev -type d -printf '.' | wc -c
find /run/media/deck/blAIneXPLAT/ -xdev -mindepth 1 -maxdepth 1 -printf '%y\t%p\n'
du -x -B1 --max-depth=1 /run/media/deck/blAIneXPLAT/ | sort -n
find /run/media/deck/blAIneXPLAT/ -xdev -type f -printf '%s\t%p\n' | sort -n | tail -n 50
find /run/media/deck/blAIneXPLAT/ -xdev -type l -printf '%p -> %l\n'
find /run/media/deck/blAIneXPLAT/ -xdev -xtype l -printf '%p -> %l\n'
find /run/media/deck/blAIneXPLAT/ -xdev \( -type s -o -type p -o -type b -o -type c \) -printf '%y\t%p\n'
```

Do not calculate hashes for every file during this operation.

## Inspect the Toshiba destination

Inspect only enough of the Toshiba filesystem to determine:

- current filesystem type;
- current partition layout;
- current label;
- current used and free capacity;
- whether it contains any existing data;
- total apparent data size;
- top-level entries;
- whether anything must be preserved before formatting.

Do not assume the Toshiba is disposable merely because it is intended for reformatting.

## Cross-platform filesystem planning

The intended use of the Toshiba is transferring files between Windows and Linux.

Evaluate the appropriate filesystem for this use based on:

- Windows read/write compatibility;
- Linux read/write compatibility;
- large-file support;
- volume-size support;
- crash resilience;
- symbolic-link behavior;
- executable bits;
- ownership and permission preservation;
- case sensitivity;
- filename restrictions;
- portability;
- suitability for archives and ordinary transferred files.

Do not select a filesystem solely from the historical `blAIneXPLAT` name.

State the recommended filesystem and explain the tradeoffs.

The intended role is general cross-platform transfer storage, not the authoritative ext4 project/database filesystem.

## Naming and label plan

Determine:

- the current label of the old XPLAT drive;
- the current label of the Toshiba;
- whether duplicate labels would occur;
- whether the old drive should be renamed before or after migration;
- the safest order for assigning the new XPLAT label;
- how the operating system is expected to derive the mount path from the filesystem label.

Do not change any label during this operation.

## Migration-planning requirements

Prepare an exact proposed migration sequence that:

1. positively identifies source and destination by stable physical identity;
2. confirms the Toshiba destination is the correct disk;
3. confirms the Toshiba contains no unpreserved data;
4. records the current source inventory;
5. reformats only the approved Toshiba partition;
6. assigns the approved XPLAT label;
7. remounts or reconnects the new filesystem;
8. copies the complete source hierarchy;
9. preserves timestamps and ordinary file data as far as the selected filesystem permits;
10. records any metadata that cannot be preserved;
11. verifies file counts, byte counts, and file contents;
12. leaves the old source drive unchanged until verification passes;
13. does not prepare the old source drive for Windows until a later, separately approved operation.

Provide the exact proposed commands, but do not run any command that writes data.

Do not use ambiguous device paths in proposed destructive commands without also identifying the required vendor, model, serial, capacity, and partition.

## Required final report

Return a structured report with:

### 1. Physical device map

For the internal drive and each of the three removable drives:

- device;
- vendor;
- model;
- serial;
- capacity;
- transport;
- partitions;
- filesystems;
- labels;
- UUIDs;
- mounts.

### 2. Role assignment

State which physical disk is:

- the current internal Steam Deck drive;
- the former 1 TB Steam Deck drive intended for Windows;
- the 476 GB Samsung ext4 project/database drive;
- the 1 TB Toshiba intended to become the new XPLAT drive.

If any assignment cannot be proven, state that clearly and stop.

### 3. Current XPLAT inventory

Include:

- backing physical disk;
- filesystem;
- total data size;
- file and directory counts;
- top-level size breakdown;
- special compatibility concerns.

### 4. Toshiba destination status

Include:

- backing physical disk;
- current filesystem and label;
- existing data;
- capacity;
- usable capacity;
- whether the current XPLAT contents will fit with a reasonable safety margin.

### 5. Recommended cross-platform filesystem

State the recommendation and the material tradeoffs.

### 6. Label and mount-name plan

State exactly how the old and new labels should be handled.

### 7. Proposed migration commands

Provide the exact staged commands that would be used after explicit user approval.

Do not execute them.

### 8. Risks and blockers

Identify anything that could prevent a complete or faithful migration.

### 9. Explicit stop point

End by asking for approval of the identified Toshiba device, selected filesystem, label plan, and proposed migration commands.

Explicitly confirm that during this operation:

- no files were changed;
- no data was copied or moved;
- no device was formatted;
- no partition was changed;
- no filesystem label was changed;
- no mount state was changed;
- no AzerothCore search was performed.
:::

This establishes the physical-device proof and migration plan before Codex touches either 1 TB drive.
