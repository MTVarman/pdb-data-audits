# Benchmark sweep: covalent bond-record gaps in the entries benchmarks cite

120 protein–ligand sites, in 115 PDB entries, where the deposited coordinates place a ligand
atom at covalent bond distance from a protein atom and the entry carries no `_struct_conn`
covale row for that pair. Every one of them is cited by at least one published docking,
co-folding, affinity or covalent benchmark.

Any pipeline that decides "covalent or not" from bond records reads all 120 as non-covalent.
Join an entry list against the `entry` column to find out whether a set contains them.

| status | sites | entries | meaning |
|---|---:|---:|---|
| `removed` | 59 | — | the entry once carried a covale row for this pair; a later wwPDB revision took it away. `removal_date` gives the revision where known (56 of 59). |
| `never_recorded` | 61 | — | no covale row has been present. Invisible to a record-based filter since release. |
| **total** | **120** | **115** | |

## This is a different population from the archive-wide scan

`strict-cut-491/` is a scan of 199,603 archive entries for unrecorded bonds under fixed
thresholds. This table is the opposite direction: it starts from what 62 benchmarks cite and
checks those entries. The two overlap but neither contains the other.

| | sites |
|---|---:|
| also in the 485-site strict cut (same entry, residue number, protein atom, ligand, ligand atom) | 61 |
| not in it | 59 |

Of the 46 entries here that appear nowhere in the strict cut, 32 are `removed` records — the
strict cut is a scan for bonds that were *never* recorded, so removed records are out of its
scope by construction and live in `remediation-history/` and the 811-site removal table instead.
The remaining 14 fall outside its thresholds: 7 are non-X-ray or worse than 2.5 Å, and the
distances of the non-overlapping sites run to 2.036 Å, just past its 2.0 Å cut.

So this table should not be added to the 485, and it is not a subset of it.

## Files

| file | rows | what |
|---|---:|---|
| `covalent_record_gaps.csv` | 120 | one row per site. The join target. |
| `covalent_record_gaps_by_benchmark.csv` | 158 | one row per site per benchmark, with the full evidence text of each reading in `source_text`. |

## Columns

`entry` PDB ID. `protein_residue` / `protein_resnum` / `protein_atom` the protein side, author
numbering. `ligand` / `ligand_atom` the ligand side, chemical component ID. `distance_A` the
shortest reported distance for the site; `distance_text` the range where chains or alternate
conformers differ. `chains` where the reading states them. `resolution_A` / `method` as
deposited. `removal_date` the wwPDB revision that removed the record, for `removed` rows.
`density` whether the archive scan judged the ligand density to support the contact, where it
had a judgement. `bond_class` `protein_to_ligand`, or `residue_to_ligand` where the partner is
a residue of a peptide chain rather than the protein proper (1 site, 8CZK). `on_co_ligand`
`yes` where the unrecorded bond sits on a co-ligand rather than the ligand the benchmark scores
— read those as a caveat on the entry, not on that benchmark's result (2 sites).
`n_benchmarks` / `benchmarks` which audited sets cite the entry. `detail_source` `parsed` (106
sites) read from the audit text by pattern, `transcribed` (14) read and typed in by hand.

27 sites are cited by two or more benchmarks. 6S9W and 6S9X (AKT1 covalent-allosteric
complexes, both records removed 2025-10-01) are each cited by five.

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
4b4b90c10e0ca10e3ca87c14d2224e53d18c406c9f17719231b1597679b17119  covalent_record_gaps.csv
b7e4a1e5a30dbfb83263d28b86f877215e4f0b1af8331d63ab6a3d70634391dc  covalent_record_gaps_by_benchmark.csv
```

Bond-record state was read live at audit time from PDBj Mine `_struct_conn` queries and, where
available, a complete PDB-format header with no LINK record. Distances are as the deposited
entry reports them (LINK, REMARK 500 close contacts, or PDBj `pdbx_dist_value`), or as the
scan tables in this repository measured them. Nothing here was re-measured from coordinates.

## Limits

- Absence of a bond record is not proof of a bond. Short contacts can be modelling overlap;
  contacts well under a real bond length were excluded during the audit. The `density` column
  carries the wwPDB-derived judgement where the scan tables had one.
- Three sites rest on a single reading because full coordinate files were out of reach at audit
  time: 6WYF, 3TYQ and 7NB4. The sweep table marks them `partly` in its `recheck` column.
- A zero-row `_struct_conn` query cannot by itself separate "no bond records" from "entry
  absent from that mirror". Rows where that is the only negative say so in `source_text`.
- Coverage is what these 62 benchmarks happen to cite, not an archive-wide census. A full scan
  would find more; `strict-cut-491/` is the archive-wide count for the never-recorded class.
- `detail_source = transcribed` rows were read by eye from the audit text because the audit
  wrote them in a format the parser did not match. They are the rows to check first.
