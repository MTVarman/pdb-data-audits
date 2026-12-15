#!/usr/bin/env python3
"""Re-measure every site of covalent_record_gaps.csv in the current mmCIF files.

For each row the two atoms named must be present and 2.35 A apart or closer in at least one
chain, the shortest and longest distances must equal distance_A and distance_max_A, the chains
and copies must match, and no _struct_conn row of any type may join the pair.

    python3 verify_sites.py [--cif-dir DIR]

Files are read from DIR (default ./cif_cache) and downloaded from files.rcsb.org when absent.
Needs gemmi. The archive revises entries every week, so a failure after 15 December 2026 can be
a real change in an entry rather than an error in the table.
"""
import argparse, csv, os, sys, urllib.request
import gemmi

HERE = os.path.dirname(os.path.abspath(__file__))
WATER = {"HOH", "DOD", "WAT", "H2O"}
CUTOFF = 2.35


def read_entry(pid, cif_dir):
    path = os.path.join(cif_dir, pid + ".cif")
    if not os.path.exists(path):
        os.makedirs(cif_dir, exist_ok=True)
        with urllib.request.urlopen(f"https://files.rcsb.org/download/{pid}.cif", timeout=120) as r:
            data = r.read()
        with open(path, "wb") as fh:
            fh.write(data)
    block = gemmi.cif.read(path).sole_block()
    st = gemmi.make_structure_from_block(block)
    st.setup_entities()
    atoms = []
    for ch in st[0]:
        for rs in ch:
            if rs.entity_type == gemmi.EntityType.Water or rs.name in WATER:
                continue
            for at in rs:
                if at.element.name in ("H", "D"):
                    continue
                atoms.append((ch.name, rs.name, str(rs.seqid.num), rs.seqid.icode.strip(), at.name,
                              "" if at.altloc == "\0" else at.altloc, at.pos))
    sc = block.get_mmcif_category("_struct_conn.")
    n = len(next(iter(sc.values()))) if sc else 0

    def col(tag):
        return [("" if v in (None, False) else str(v)) for v in sc.get(tag, [None] * n)]

    def side(i):
        comp = col(f"ptnr{i}_auth_comp_id")
        comp = comp if any(comp) else col(f"ptnr{i}_label_comp_id")
        seq = col(f"ptnr{i}_auth_seq_id")
        seq = seq if any(seq) else col(f"ptnr{i}_label_seq_id")
        return list(zip(comp, seq, col(f"ptnr{i}_label_atom_id")))

    return atoms, list(zip(side(1), side(2)))


def measure(atoms, conn, row):
    res, num, pa, lig, la = (row[k].strip().upper() for k in
                             ("protein_residue", "protein_resnum", "protein_atom", "ligand", "ligand_atom"))
    protein = [a for a in atoms if a[1] == res and a[2] == num and a[4] == pa]
    dists, chains = [], set()
    for a in protein:
        best = None
        for b in atoms:
            if b[1] != lig or b[4] != la or b[:4] == a[:4]:
                continue
            if a[5] and b[5] and a[5] != b[5]:          # different alternate conformers
                continue
            d = a[6].dist(b[6])
            if d <= CUTOFF and (best is None or d < best):
                best = d
        if best is not None:
            dists.append(best)
            chains.add(a[0])

    def is_pair(x, y):
        return (x[0].upper(), x[1], x[2].upper()) == (res, num, pa) and y[0].upper() == lig and y[2].upper() == la

    joined = sum(1 for x, y in conn if is_pair(x, y) or is_pair(y, x))
    return dists, chains, len({a[0] for a in protein}), joined


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cif-dir", default=os.path.join(HERE, "cif_cache"))
    args = ap.parse_args()
    with open(os.path.join(HERE, "covalent_record_gaps.csv"), newline="") as fh:
        rows = list(csv.DictReader(fh))
    entries, failed = {}, []
    for row in rows:
        pid = row["entry"].upper()
        if pid not in entries:
            entries[pid] = read_entry(pid, args.cif_dir)
        dists, chains, n_chains, joined = measure(*entries[pid], row)
        problems = []
        if not dists:
            problems.append(f"no contact within {CUTOFF} A")
        else:
            if abs(min(dists) - float(row["distance_A"])) > 0.0015:
                problems.append(f"shortest {min(dists):.3f}, table {row['distance_A']}")
            if abs(max(dists) - float(row["distance_max_A"])) > 0.0015:
                problems.append(f"longest {max(dists):.3f}, table {row['distance_max_A']}")
            if "/".join(sorted(chains)) != row["chains"]:
                problems.append(f"chains {'/'.join(sorted(chains))}, table {row['chains']}")
            if f"{len(chains)} of {n_chains}" != row["copies"]:
                problems.append(f"copies {len(chains)} of {n_chains}, table {row['copies']}")
        if joined:
            problems.append(f"{joined} struct_conn row(s) join the pair")
        if problems:
            site = f"{pid} {row['protein_residue']}{row['protein_resnum']} {row['protein_atom']} - {row['ligand']} {row['ligand_atom']}"
            failed.append(site + ": " + "; ".join(problems))
    status = {s: sum(1 for r in rows if r["status"] == s) for s in ("removed", "never_recorded")}
    print(f"{len(rows)} sites in {len(entries)} entries ({status['removed']} removed, {status['never_recorded']} never recorded)")
    print(f"measured again: {len(rows) - len(failed)} confirmed, {len(failed)} not")
    for line in failed:
        print("  FAIL", line)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
