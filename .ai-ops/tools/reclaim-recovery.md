# Read-only local recovery
Use user-owned media only. Stop writes immediately. Physically write-protect
where possible and use a read-only mount or forensic image with a verified hash.
Inspect the image, never the only source. Recovery tools/carving for ext4/FAT/NTFS
must write output to a separate device; no automatic repair, format, deletion,
or mounting with uncertain permissions. Avoid commands against production
disks; confirm device identity and backups with an operator. Treat recovered
files as private and do not auto-open or upload. Reclaim is a reference pending
licence, provenance, dependency and privacy review; no install/scan here.
