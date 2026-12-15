# Benchmark sweep: covalent bond-record gaps in the entries benchmarks cite

116 protein–ligand sites, in 115 PDB entries, where the deposited coordinates place a ligand
atom at covalent bond distance from a protein atom and the entry carries no `_struct_conn` row
for that pair. Every one of them is cited by at least one published docking, co-folding,
affinity or covalent benchmark.

Any pipeline that decides "covalent or not" from bond records reads all 116 as non-covalent.
Join an entry list against the `entry` column to find out whether a set contains them.

| status | sites | meaning |
|---|---:|---|
| `removed` | 65 | an earlier file of the entry carries a covale row for this pair; the current file does not. |
| `never_recorded` | 51 | no covale row for this pair is known in any file of the entry. |
| **total** | **116** | in 115 entries; 4QLQ carries two sites |

## Measured in the current files

Every site was measured on 15 December 2026 in the mmCIF file RCSB served that day. At all
116 the two atoms are present at bond distance in at least one chain, and no `_struct_conn` row
of any type joins them. The shortest distance per site runs from 1.27 to 2.15 Å, median
1.76; 6 sites are above 2.0 Å. `distance_A` is the shortest distance over the chains that show
the contact, `distance_max_A` the longest, `chains` names those chains and `copies` counts them
against the chains that carry the residue (99 sites show the contact in every one).

The distances the audit quoted from the entries' own records agree with the coordinates:
157 of the 158 readings quote a value inside the measured range of their site, and all 158 are
within 0.05 Å of a measured value.

## Removed or never recorded

`status` rests on the strongest evidence there is for the site, and `status_basis` says which.

| `status_basis` | sites | evidence |
|---|---:|---|
| `file_history` | 100 | an earlier file of the entry was set beside the current one: `../remediation-history/` for sites in the strict cut, `../reactive-residues/removed_811_classified.csv` for records removed since May 2024. |
| `revision_history` | 10 | no earlier file compared. The entry's revision history lists no change to `struct_conn` since release. |
| `sweep_reading` | 6 | the audit's reading of the current entry. `struct_conn` has been revised and no earlier file was compared. |

`sweep_status` keeps the audit's own reading of each entry. It differs from `status` at 10 sites.
9 were read as never recorded and an earlier file carries the record: 1OHL, 2WOX, 4U6W, 5YJO, 5YR5, 6G3Z, 6P4E, 6WSB, 7RP3.
One, 3N3G, was read as removed on 25 December 2024; its bond records were revised that day and
no earlier file retrieved carries the bond. `history_note` gives the detail for each.

`removal_date` is given where a file comparison fixes the removal to one revision, at 62 of the
65 removed sites: 2024-12-25 at 24, 2025-10-01 at 22, 2025-09-17 at 9, and 7 sites on 6 other
dates. One of those is from 2019 (5YJO). For the other 3, `history_note` lists the revisions it lies between.

## How this table relates to the others here

`../strict-cut-491/` is a scan of 199,603 archive entries for bonds with no record in the current
file, under fixed thresholds. 135 of its 485 sites once had a record.
`../reactive-residues/removed_811_classified.csv` lists sites whose record was removed by
revisions after 22 May 2024. This table runs the other way: it starts from what 62 benchmarks
cite and checks those entries.

| | sites |
|---|---:|
| in the strict cut (`in_strict_cut`) | 69 |
| in the removal table (`in_removal_table`) | 56 |
| in both | 24 |
| in neither | 15 |

Of the 47 sites outside the strict cut, 1 is cryo-EM, 12 are at worse than 2.5 Å and 6 have a
shortest distance above 2.0 Å, all outside its limits. The other 28 are X-ray, 2.5 Å or better and
2.0 Å or closer; why they are absent is not established here. The strict cut also applies a
nucleophile list, a bond-length window for each element pair and ligand-class exclusions, and
it scanned the 13 October 2026 snapshot.

The three tables overlap and none contains another, so their counts must not be added.

## Files

| file | rows | what |
|---|---:|---|
| `covalent_record_gaps.csv` | 116 | one row per site. The join target. |
| `covalent_record_gaps_by_benchmark.csv` | 158 | one row per site per benchmark, with the full evidence text of each reading in `source_text`. |
| `clean_set_sweep_table_both_rounds.csv` | 907 | the source table: every audited claim of both rounds and every finding kind, one row per claim (`target` is the benchmark, `verdict` the result). Identical to the file of that name in the Zenodo record. |

## Columns

`entry` PDB ID. `status`, `status_basis`, `sweep_status`, `removal_date` and `history_note` as
above. `protein_residue` / `protein_resnum` / `protein_atom` the protein side, author numbering.
`ligand` / `ligand_atom` the ligand side, chemical component ID and atom name. `distance_A`,
`distance_max_A`, `chains` and `copies` as measured. `resolution_A` / `method` from the entry.
`density` whether the archive scan judged the ligand density to support the contact, where the
audit carried a judgement. `bond_class` `protein_to_ligand`, or `residue_to_ligand` where the
partner is a residue of a peptide chain rather than the protein proper (1 site, 8CZK).
`on_co_ligand` `yes` where the unrecorded bond sits on a co-ligand rather than the ligand the
benchmark scores; read it as a caveat on the entry, not on that benchmark's result (1 site, 6M73).
`in_strict_cut` / `in_removal_table` `yes` where the same atom pair is in that table.
`n_benchmarks` / `benchmarks` which audited sets cite the entry. `detail_source` how the atom
names were read: `parsed` from the audit text by pattern (92 sites), `transcribed` from it by
hand (14), `coordinates` where the text was ambiguous and the names were taken from the
coordinate file (10).

The per-benchmark file adds `benchmark`, `round`, `distance_reported` (the distance the reading
quoted) and `source_text`.

28 sites are cited by two or more benchmarks. 6S9W and 6S9X (AKT1 covalent-allosteric
complexes, both records removed 2025-10-01) are each cited by 5.

## Provenance

Derived from the Clean set sweep of 62 docking, co-folding, affinity and covalent benchmarks and
papers, round one 1 December 2026 and round two 15 December 2026: the 158 confirmed bond-record
findings among its 287 confirmed findings over 907 audited claims. Every round-two confirmed
finding was re-fetched at the deposited entry by an independent second pass that had not seen
the first reading; 194 of 200 held in full, 6 in part, none was overturned.

Source tables, SHA-256:

```
58d0ae3e92ae065172c301983468fabbac97466fbd0e5ffc4071d34fe6a12bbc  clean_set_sweep_table_both_rounds.csv
d4faa85197364d2d0b89d213a8583f6fffe0f86315271f3d887aac8ecf7e8f5e  clean_set_sweep_table_round2.csv
dc5c9693d41224f0b070cd4cfa15102c871c62ea8a8154b769a087882ddd4874  clean_set_sweep_findings_note.md
0a619919f4c79d88321e205a6ce2448644d98d977dde18b17a2c8022f4db3275  per_target_log_round2.md
```

Tables filed here, SHA-256:

```
657451b83e06920851070d54f2f8360aa7adaa8a109749ec494c9701d19e8ec4  covalent_record_gaps.csv
f4236847c70210f9152d84d0ca677c9299c2069daeed0c09098fd259a43815b6  covalent_record_gaps_by_benchmark.csv
```

Coordinates and bond records: the mmCIF file of each of the 115 entries, downloaded from
files.rcsb.org on 15 December 2026. File history: the two tables named above.
`verify_sites.py` repeats the measurement for every row from freshly downloaded files.

## Limits

- Absence of a bond record is not proof of a bond. Short contacts can be modelling overlap, and
  contacts well under a real bond length were excluded during the audit. The `density` column
  carries the wwPDB-derived judgement where the audit had one.
- Distances are between deposited atom positions. Symmetry copies were not generated; every
  contact here lies inside the deposited asymmetric unit.
- At 8JCJ and 8JCM the revision that removed the Cys145–H2S record added Cys145–inhibitor and
  inhibitor–H2S records. The Cys145 SG to H2S S distance is still 1.97 and 2.08 Å. Read those
  two as a re-description of the same adduct.
- `never_recorded` on `revision_history` or `sweep_reading` evidence means no earlier file was
  compared. 9 sites the audit read that way had a record once a file was compared.
- Coverage is what these 62 benchmarks happen to cite, not an archive-wide census.

Michael T. Varman, ORCID 0009-0001-9453-0226, Morphogenesis Analytics.
