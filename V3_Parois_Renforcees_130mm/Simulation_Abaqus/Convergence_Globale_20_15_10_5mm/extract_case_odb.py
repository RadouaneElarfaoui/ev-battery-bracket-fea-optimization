#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
extract_case_odb.py
Abaqus-Python ODB/DAT post-processing script for the V3 global mesh convergence study.

Usage:
  abaqus python extract_case_odb.py \
      --case-dir <dir> \
      --static-odb <static.odb> \
      --modal-odb <modal.odb> \
      --seed-mm <float> \
      [--wall-static <sec>] \
      [--wall-modal <sec>] \
      [--out-json <results.json>]
"""

import argparse
import json
import math
import os
import re
import sys

import numpy as np
from odbAccess import openOdb
from abaqusConstants import INTEGRATION_POINT, MISES


def resolve_path(case_dir, path_arg):
    if not path_arg:
        return None
    if os.path.isabs(path_arg):
        return path_arg
    cand = os.path.join(case_dir, path_arg)
    if os.path.exists(cand):
        return cand
    return os.path.abspath(path_arg)


def parse_dat_timing(dat_path):
    """Extract TOTAL CPU TIME (SEC) and WALLCLOCK TIME (SEC) from an Abaqus .dat file."""
    cpu_s = None
    wall_s = None
    if not dat_path or not os.path.isfile(dat_path):
        return cpu_s, wall_s
    try:
        with open(dat_path, "r", errors="replace") as f:
            text = f.read()
        cpu_matches = re.findall(r"TOTAL\s+CPU\s+TIME\s*\(SEC\)\s*=\s*([0-9.eE+-]+)", text)
        wall_matches = re.findall(r"WALLCLOCK\s+TIME\s*\(SEC\)\s*=\s*([0-9.eE+-]+)", text)
        if cpu_matches:
            cpu_s = float(cpu_matches[-1])
        if wall_matches:
            wall_s = float(wall_matches[-1])
    except Exception:
        pass
    return cpu_s, wall_s


def parse_modal_dat(dat_path):
    """Parse eigenvalue output, participation factors, and effective mass from modal .dat."""
    result = {
        "dat_found": False,
        "eigenvalues": {},
        "participation_factors": {},
        "effective_mass": {},
        "total_effective_mass": None,
    }
    if not dat_path or not os.path.isfile(dat_path):
        return result
    result["dat_found"] = True

    try:
        with open(dat_path, "r", errors="replace") as f:
            lines = f.readlines()
    except Exception:
        return result

    section = None
    for line in lines:
        u = line.upper()
        if "E I G E N V A L U E" in u and "O U T P U T" in u:
            section = "EIG"
            continue
        elif "P A R T I C I P A T I O N" in u and "F A C T O R S" in u:
            section = "PART"
            continue
        elif "E F F E C T I V E" in u and "M A S S" in u:
            section = "EFF"
            continue
        elif "THE ANALYSIS HAS BEEN COMPLETED" in u or "A N A L Y S I S   C O M P L E T E" in u:
            section = None
            continue

        stripped = line.strip()
        if not stripped:
            continue

        if section == "EIG":
            # ModeNo  Eigenvalue  Freq(rad/s)  Freq(Hz)  GenMass  [CompositeDamping]
            m = re.match(
                r"^(\d+)\s+([+-]?\d+\.\d+(?:[eE][+-]?\d+)?)\s+([+-]?\d+\.\d+(?:[eE][+-]?\d+)?)\s+"
                r"([+-]?\d+\.\d+(?:[eE][+-]?\d+)?)\s+([+-]?\d+\.\d+(?:[eE][+-]?\d+)?)",
                stripped,
            )
            if m:
                mode_no = int(m.group(1))
                result["eigenvalues"][mode_no] = {
                    "eigenvalue": float(m.group(2)),
                    "freq_rad_s": float(m.group(3)),
                    "freq_hz": float(m.group(4)),
                    "generalized_mass": float(m.group(5)),
                }
        elif section == "PART":
            m = re.match(r"^(\d+)\s+((?:[+-]?\d+\.\d+(?:[eE][+-]?\d+)?\s*){6})", stripped)
            if m:
                mode_no = int(m.group(1))
                vals = [float(x) for x in m.group(2).split()[:6]]
                result["participation_factors"][mode_no] = {
                    "X": vals[0], "Y": vals[1], "Z": vals[2],
                    "RX": vals[3], "RY": vals[4], "RZ": vals[5],
                }
        elif section == "EFF":
            if stripped.upper().startswith("TOTAL"):
                nums = re.findall(r"[+-]?\d+\.\d+(?:[eE][+-]?\d+)?", stripped)
                if len(nums) >= 6:
                    vals = [float(x) for x in nums[:6]]
                    result["total_effective_mass"] = {
                        "X": vals[0], "Y": vals[1], "Z": vals[2],
                        "RX": vals[3], "RY": vals[4], "RZ": vals[5],
                    }
                    section = None
            else:
                m = re.match(r"^(\d+)\s+((?:[+-]?\d+\.\d+(?:[eE][+-]?\d+)?\s*){6})", stripped)
                if m:
                    mode_no = int(m.group(1))
                    vals = [float(x) for x in m.group(2).split()[:6]]
                    result["effective_mass"][mode_no] = {
                        "X": vals[0], "Y": vals[1], "Z": vals[2],
                        "RX": vals[3], "RY": vals[4], "RZ": vals[5],
                    }

    return result


def parse_bc_sets_from_inp(inp_path):
    """Return set of uppercase node-set names referenced in *BOUNDARY blocks in .inp."""
    bc_sets = set()
    if not inp_path or not os.path.isfile(inp_path):
        return bc_sets
    try:
        in_bc = False
        with open(inp_path, "r", errors="replace") as f:
            for line in f:
                s = line.strip()
                if not s or s.startswith("**"):
                    continue
                if s.startswith("*"):
                    in_bc = s.upper().startswith("*BOUNDARY")
                    continue
                if in_bc:
                    token = s.split(",")[0].strip().upper()
                    if token and not token.isdigit():
                        bc_sets.add(token)
    except Exception:
        pass
    return bc_sets


def collect_mesh_and_bc_info(odb, inp_path=None):
    """Collect node/element counts, instance metadata, and BC node coordinates."""
    ra = odb.rootAssembly
    total_nodes = len(ra.nodes)
    total_elems = len(ra.elements)
    instances_info = {}

    for inst_name, inst in ra.instances.items():
        n_nodes = len(inst.nodes)
        n_elems = len(inst.elements)
        total_nodes += n_nodes
        total_elems += n_elems
        et_counts = {}
        for el in inst.elements:
            et = el.type
            et_counts[et] = et_counts.get(et, 0) + 1
        instances_info[inst_name] = {
            "num_nodes": n_nodes,
            "num_elements": n_elems,
            "element_types": et_counts,
        }

    # Collect BC / fixation node coordinates & (inst_name, label) pairs
    inp_bc_sets = parse_bc_sets_from_inp(inp_path)
    bc_keywords = ("FIX", "ENCASTRE", "BC", "CLAMP", "APPUI", "SUPPORT", "VIS", "BOLT", "TROU", "LOCK", "PIN", "BOUND")
    bc_node_keys = set()
    bc_coords_list = []
    bc_set_names_used = []

    def add_nodeset(ns_name, ns):
        bc_set_names_used.append(ns_name)
        for node_seq_idx, node_seq in enumerate(ns.nodes):
            inst_n = ns.instanceNames[node_seq_idx] if node_seq_idx < len(ns.instanceNames) else ""
            for nd in node_seq:
                key = (inst_n, int(nd.label))
                if key not in bc_node_keys:
                    bc_node_keys.add(key)
                    bc_coords_list.append(nd.coordinates)

    # Assembly-level nodeSets
    for ns_name, ns in ra.nodeSets.items():
        u = ns_name.upper()
        if u in inp_bc_sets or any(k in u for k in bc_keywords):
            add_nodeset("ASSEMBLY." + ns_name, ns)

    # Instance-level nodeSets
    for inst_name, inst in ra.instances.items():
        for ns_name, ns in inst.nodeSets.items():
            full_u = (inst_name + "." + ns_name).upper()
            u = ns_name.upper()
            if full_u in inp_bc_sets or u in inp_bc_sets or any(k in u for k in bc_keywords):
                bc_set_names_used.append(inst_name + "." + ns_name)
                for nd in ns.nodes:
                    key = (inst_name, int(nd.label))
                    if key not in bc_node_keys:
                        bc_node_keys.add(key)
                        bc_coords_list.append(nd.coordinates)

    bc_coords = np.array(bc_coords_list, dtype=np.float64) if bc_coords_list else np.zeros((0, 3), dtype=np.float64)

    return {
        "num_nodes": int(total_nodes),
        "num_elements": int(total_elems),
        "instances": instances_info,
        "bc_node_keys": bc_node_keys,
        "bc_coords": bc_coords,
        "bc_set_names": sorted(set(bc_set_names_used)),
    }


def get_node_coord_map(odb):
    """Build (instance_name, node_label) -> (x, y, z) lookup dict."""
    ra = odb.rootAssembly
    coord_map = {}
    for nd in ra.nodes:
        coord_map[("", int(nd.label))] = (float(nd.coordinates[0]), float(nd.coordinates[1]), float(nd.coordinates[2]))
    for inst_name, inst in ra.instances.items():
        for nd in inst.nodes:
            coord_map[(inst_name, int(nd.label))] = (float(nd.coordinates[0]), float(nd.coordinates[1]), float(nd.coordinates[2]))
    return coord_map


def get_element_centroid_and_nodes(odb, inst_name, elem_label, coord_map):
    """Return centroid [x,y,z] and list of node labels for a given element."""
    ra = odb.rootAssembly
    inst = ra.instances[inst_name] if inst_name in ra.instances else None
    if inst is None:
        return None, []
    try:
        el = inst.getElementFromLabel(int(elem_label))
    except Exception:
        return None, []
    conn = [int(n) for n in el.connectivity]
    pts = [coord_map[(inst_name, n)] for n in conn if (inst_name, n) in coord_map]
    if not pts:
        return None, conn
    arr = np.array(pts, dtype=np.float64)
    centroid = arr.mean(axis=0)
    return [float(centroid[0]), float(centroid[1]), float(centroid[2])], conn


def min_dist_to_bc(pt, bc_coords):
    if pt is None or bc_coords.shape[0] == 0:
        return None
    diff = bc_coords - np.array(pt, dtype=np.float64)
    dists = np.sqrt(np.sum(diff * diff, axis=1))
    return float(np.min(dists))


def extract_modal(modal_odb_path, modal_dat_path):
    """Extract modal frequencies, Mode 1 displacement pattern, and .dat effective masses."""
    dat_info = parse_modal_dat(modal_dat_path)
    odb = openOdb(modal_odb_path, readOnly=True)
    try:
        ra = odb.rootAssembly
        coord_map = get_node_coord_map(odb)

        # Find frequency step
        freq_step = None
        for s in odb.steps.values():
            if "FREQUENCY" in s.procedure.upper() or len(s.frames) > 1:
                freq_step = s
                break
        if freq_step is None and len(odb.steps) > 0:
            freq_step = list(odb.steps.values())[-1]

        modes = []
        mode1_frame = None
        if freq_step is not None:
            for fr in freq_step.frames:
                freq = getattr(fr, "frequency", None)
                fid = int(getattr(fr, "frameId", 0))
                if fid == 0 and (freq is None or freq == 0.0):
                    continue
                mode_num = len(modes) + 1
                f_hz = float(freq) if freq is not None else 0.0
                entry = {
                    "mode": mode_num,
                    "frame_id": fid,
                    "frequency_hz": round(f_hz, 6),
                    "description": str(getattr(fr, "description", "")),
                }
                if mode_num in dat_info["eigenvalues"]:
                    entry["generalized_mass"] = dat_info["eigenvalues"][mode_num]["generalized_mass"]
                if mode_num in dat_info["participation_factors"]:
                    entry["participation_factors"] = dat_info["participation_factors"][mode_num]
                if mode_num in dat_info["effective_mass"]:
                    entry["effective_mass"] = dat_info["effective_mass"][mode_num]
                modes.append(entry)
                if mode_num == 1:
                    mode1_frame = fr

        F1_hz = modes[0]["frequency_hz"] if modes else None

        # Mode 1 shape diagnostics
        mode1_info = {}
        if mode1_frame is not None and "U" in mode1_frame.fieldOutputs:
            u_field = mode1_frame.fieldOutputs["U"]
            sum_sq = np.zeros(3, dtype=np.float64)
            n_pts = 0
            max_mag = -1.0
            max_vec = [0.0, 0.0, 0.0]
            max_label = None
            max_inst = ""

            for blk in u_field.bulkDataBlocks:
                data = np.asarray(blk.data, dtype=np.float64)
                if data.ndim == 1:
                    continue
                ncols = min(3, data.shape[1])
                u3 = np.zeros((data.shape[0], 3), dtype=np.float64)
                u3[:, :ncols] = data[:, :ncols]
                mags = np.sqrt(np.sum(u3 * u3, axis=1))
                sum_sq += np.sum(u3 * u3, axis=0)
                n_pts += u3.shape[0]
                idx = int(np.argmax(mags))
                if float(mags[idx]) > max_mag:
                    max_mag = float(mags[idx])
                    max_vec = [float(u3[idx, 0]), float(u3[idx, 1]), float(u3[idx, 2])]
                    max_label = int(blk.nodeLabels[idx]) if blk.nodeLabels is not None else None
                    max_inst = blk.instance.name if blk.instance is not None else ""

            total_sq = float(np.sum(sum_sq)) if np.sum(sum_sq) > 0 else 1.0
            frac = sum_sq / total_sq
            axes = ["X", "Y", "Z"]
            dom_axis = axes[int(np.argmax(frac))]
            abs_max_vec = [abs(v) for v in max_vec]
            max_node_dom_axis = axes[int(np.argmax(abs_max_vec))]
            max_coords = list(coord_map.get((max_inst, max_label), (None, None, None))) if max_label is not None else None

            mode1_info = {
                "dominant_direction": dom_axis,
                "energy_fraction": {
                    "X": round(float(frac[0]), 4),
                    "Y": round(float(frac[1]), 4),
                    "Z": round(float(frac[2]), 4),
                },
                "max_U_magnitude": round(max_mag, 6),
                "max_U_vector": [round(v, 6) for v in max_vec],
                "max_U_node_dominant_direction": max_node_dom_axis,
                "max_U_node_label": max_label,
                "max_U_instance": max_inst,
                "max_U_coords_mm": [round(c, 3) if c is not None else None for c in max_coords] if max_coords else None,
            }
            if 1 in dat_info["effective_mass"]:
                eff1 = dat_info["effective_mass"][1]
                mode1_info["effective_mass"] = eff1
                if dat_info["total_effective_mass"]:
                    tot = dat_info["total_effective_mass"]
                    mode1_info["effective_mass_pct_of_extracted"] = {
                        k: round(100.0 * eff1[k] / tot[k], 2) if tot[k] > 0 else 0.0
                        for k in ("X", "Y", "Z")
                    }
            if 1 in dat_info["participation_factors"]:
                mode1_info["participation_factors"] = dat_info["participation_factors"][1]
            if 1 in dat_info["eigenvalues"]:
                mode1_info["generalized_mass"] = dat_info["eigenvalues"][1]["generalized_mass"]

        return {
            "F1_hz": F1_hz,
            "modes_1_to_5": modes[:5],
            "num_modes_extracted": len(modes),
            "mode1_verification": mode1_info,
            "dat_parsed": dat_info["dat_found"],
            "total_effective_mass": dat_info["total_effective_mass"],
        }
    finally:
        odb.close()


def extract_static(static_odb_path, static_inp_path, seed_mm):
    """Extract mesh info, per-step and overall Von Mises stress, coordinates, and singularity diagnostics."""
    odb = openOdb(static_odb_path, readOnly=True)
    try:
        mesh_info = collect_mesh_and_bc_info(odb, static_inp_path)
        coord_map = get_node_coord_map(odb)
        bc_coords = mesh_info["bc_coords"]
        bc_node_keys = mesh_info["bc_node_keys"]

        steps_out = {}
        overall_max = -1.0
        critical_step = None

        for step_name, step in odb.steps.items():
            if not step.frames:
                continue
            frame = step.frames[-1]
            if "S" not in frame.fieldOutputs:
                continue

            s_field = frame.fieldOutputs["S"]
            try:
                s_ip = s_field.getSubset(position=INTEGRATION_POINT)
                s_mises_field = s_ip.getScalarField(invariant=MISES)
            except Exception:
                s_mises_field = s_field.getScalarField(invariant=MISES)

            all_mises_chunks = []
            best_val = -1.0
            best_el = None
            best_inst = ""

            # Track top elements (max over integration points per element)
            top_candidates = []  # list of (val, inst_name, elem_label)

            for blk in s_mises_field.bulkDataBlocks:
                vals = np.asarray(blk.data, dtype=np.float64).ravel()
                if vals.size == 0:
                    continue
                all_mises_chunks.append(vals)
                inst_n = blk.instance.name if blk.instance is not None else ""
                el_labels = blk.elementLabels

                idx = int(np.argmax(vals))
                v_max = float(vals[idx])
                if v_max > best_val:
                    best_val = v_max
                    best_el = int(el_labels[idx]) if el_labels is not None else None
                    best_inst = inst_n

                # Gather top 20 integration points in this block for top-5 unique elements
                if el_labels is not None:
                    k = min(25, vals.size)
                    top_idx = np.argpartition(vals, -k)[-k:]
                    for ti in top_idx:
                        top_candidates.append((float(vals[ti]), inst_n, int(el_labels[ti])))

            if not all_mises_chunks:
                continue

            all_mises = np.concatenate(all_mises_chunks)
            p50 = float(np.percentile(all_mises, 50.0))
            p95 = float(np.percentile(all_mises, 95.0))
            p99 = float(np.percentile(all_mises, 99.0))
            p995 = float(np.percentile(all_mises, 99.5))
            p999 = float(np.percentile(all_mises, 99.9))

            # Peak element coordinates & BC proximity
            centroid, conn = get_element_centroid_and_nodes(odb, best_inst, best_el, coord_map)
            dist_bc = min_dist_to_bc(centroid, bc_coords)
            on_bc = any((best_inst, n) in bc_node_keys for n in conn)
            near_bc_thresh = max(15.0, 1.5 * float(seed_mm))
            near_bc = bool(on_bc or (dist_bc is not None and dist_bc <= near_bc_thresh))

            # Top 5 unique elements
            top_candidates.sort(key=lambda x: x[0], reverse=True)
            seen_el = set()
            top5 = []
            for v, iname, elab in top_candidates:
                if (iname, elab) in seen_el:
                    continue
                seen_el.add((iname, elab))
                c_el, conn_el = get_element_centroid_and_nodes(odb, iname, elab, coord_map)
                d_el = min_dist_to_bc(c_el, bc_coords)
                on_bc_el = any((iname, n) in bc_node_keys for n in conn_el)
                top5.append({
                    "mises_mpa": round(v, 3),
                    "instance": iname,
                    "element_label": elab,
                    "coords_mm": [round(x, 2) for x in c_el] if c_el else None,
                    "dist_to_bc_mm": round(d_el, 2) if d_el is not None else None,
                    "on_bc_node": on_bc_el,
                })
                if len(top5) >= 5:
                    break

            # Max displacement in this static step
            max_u_mm = None
            if "U" in frame.fieldOutputs:
                u_max = 0.0
                for blk in frame.fieldOutputs["U"].bulkDataBlocks:
                    d = np.asarray(blk.data, dtype=np.float64)
                    if d.ndim == 2 and d.shape[0] > 0:
                        ncols = min(3, d.shape[1])
                        m = float(np.max(np.sqrt(np.sum(d[:, :ncols] ** 2, axis=1))))
                        if m > u_max:
                            u_max = m
                max_u_mm = round(u_max, 4)

            ratio_p995 = round(best_val / p995, 3) if p995 > 0 else None
            ratio_p99 = round(best_val / p99, 3) if p99 > 0 else None

            if on_bc or near_bc:
                loc_type = "fixation/BC"
            elif ratio_p995 is not None and ratio_p995 >= 1.6:
                loc_type = "sharp_corner/local_concentration"
            else:
                loc_type = "structural_nominal"

            step_entry = {
                "max_mises_mpa": round(best_val, 3),
                "max_element_label": best_el,
                "max_instance": best_inst,
                "max_element_coords_mm": [round(x, 2) for x in centroid] if centroid else None,
                "p50_mises_mpa": round(p50, 3),
                "p95_mises_mpa": round(p95, 3),
                "p99_mises_mpa": round(p99, 3),
                "p995_mises_mpa": round(p995, 3),
                "p999_mises_mpa": round(p999, 3),
                "peak_to_p99_ratio": ratio_p99,
                "peak_to_p995_ratio": ratio_p995,
                "dist_to_bc_mm": round(dist_bc, 2) if dist_bc is not None else None,
                "peak_on_bc_node": on_bc,
                "peak_near_bc": near_bc,
                "peak_location_type": loc_type,
                "max_U_mm": max_u_mm,
                "top5_elements": top5,
            }
            steps_out[step_name] = step_entry

            if best_val > overall_max:
                overall_max = best_val
                critical_step = step_name

        crit = steps_out.get(critical_step, {}) if critical_step else {}

        static_summary = {
            "critical_step": critical_step,
            "max_mises_mpa": crit.get("max_mises_mpa"),
            "max_element_label": crit.get("max_element_label"),
            "max_instance": crit.get("max_instance"),
            "max_element_coords_mm": crit.get("max_element_coords_mm"),
            "p99_mises_mpa": crit.get("p99_mises_mpa"),
            "p995_mises_mpa": crit.get("p995_mises_mpa"),
            "p999_mises_mpa": crit.get("p999_mises_mpa"),
            "peak_to_p99_ratio": crit.get("peak_to_p99_ratio"),
            "peak_to_p995_ratio": crit.get("peak_to_p995_ratio"),
            "dist_to_bc_mm": crit.get("dist_to_bc_mm"),
            "peak_on_bc_node": crit.get("peak_on_bc_node"),
            "peak_near_bc": crit.get("peak_near_bc"),
            "peak_location_type": crit.get("peak_location_type"),
            "max_U_mm": crit.get("max_U_mm"),
            "bc_sets_detected": mesh_info["bc_set_names"],
            "num_bc_nodes_detected": int(mesh_info["bc_coords"].shape[0]),
            "steps": steps_out,
        }

        mesh_summary = {
            "num_nodes": mesh_info["num_nodes"],
            "num_elements": mesh_info["num_elements"],
            "instances": mesh_info["instances"],
        }
        return mesh_summary, static_summary
    finally:
        odb.close()


def main():
    parser = argparse.ArgumentParser(description="Extract V3 convergence metrics from static & modal ODB/DAT.")
    parser.add_argument("--case-dir", required=True, help="Case directory path")
    parser.add_argument("--static-odb", required=True, help="Static ODB path or filename in case-dir")
    parser.add_argument("--modal-odb", required=True, help="Modal ODB path or filename in case-dir")
    parser.add_argument("--seed-mm", required=True, type=float, help="Global seed size in mm")
    parser.add_argument("--wall-static", type=float, default=None, help="Measured wallclock seconds for static job")
    parser.add_argument("--wall-modal", type=float, default=None, help="Measured wallclock seconds for modal job")
    parser.add_argument("--out-json", default=None, help="Output JSON path (default: <case-dir>/results.json)")
    parser.add_argument("--case-name", default=None, help="Optional case label (default: basename of case-dir)")
    args = parser.parse_args()

    case_dir = os.path.abspath(args.case_dir)
    static_odb = resolve_path(case_dir, args.static_odb)
    modal_odb = resolve_path(case_dir, args.modal_odb)
    out_json = resolve_path(case_dir, args.out_json) if args.out_json else os.path.join(case_dir, "results.json")
    case_name = args.case_name or os.path.basename(case_dir)

    static_dat = os.path.splitext(static_odb)[0] + ".dat"
    static_inp = os.path.splitext(static_odb)[0] + ".inp"
    modal_dat = os.path.splitext(modal_odb)[0] + ".dat"

    if not os.path.isfile(static_odb):
        raise FileNotFoundError("Static ODB not found: " + static_odb)
    if not os.path.isfile(modal_odb):
        raise FileNotFoundError("Modal ODB not found: " + modal_odb)

    mesh_summary, static_summary = extract_static(static_odb, static_inp, args.seed_mm)
    modal_summary = extract_modal(modal_odb, modal_dat)

    st_cpu, st_wall_dat = parse_dat_timing(static_dat)
    mo_cpu, mo_wall_dat = parse_dat_timing(modal_dat)

    st_wall = args.wall_static if args.wall_static is not None else st_wall_dat
    mo_wall = args.wall_modal if args.wall_modal is not None else mo_wall_dat

    total_cpu = round(st_cpu + mo_cpu, 2) if (st_cpu is not None and mo_cpu is not None) else None
    total_wall = round(st_wall + mo_wall, 2) if (st_wall is not None and mo_wall is not None) else None

    result = {
        "case_name": case_name,
        "case_dir": case_dir,
        "seed_mm": float(args.seed_mm),
        "num_nodes": mesh_summary["num_nodes"],
        "num_elements": mesh_summary["num_elements"],
        "instances": mesh_summary["instances"],
        "static_odb": static_odb,
        "modal_odb": modal_odb,
        "modal": modal_summary,
        "static": static_summary,
        "timing": {
            "static_cpu_s": st_cpu,
            "static_wall_dat_s": st_wall_dat,
            "static_wall_measured_s": args.wall_static,
            "static_wall_s": st_wall,
            "modal_cpu_s": mo_cpu,
            "modal_wall_dat_s": mo_wall_dat,
            "modal_wall_measured_s": args.wall_modal,
            "modal_wall_s": mo_wall,
            "total_cpu_s": total_cpu,
            "total_wall_s": total_wall,
        },
    }

    os.makedirs(os.path.dirname(out_json), exist_ok=True)
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    print(
        "[OK] {case} (seed={seed} mm): nodes={n}, elems={e}, F1={f1} Hz (dir={d}), "
        "VM_max={vm} MPa (p995={p995}, loc={loc}, step={st}), total_wall={tw} s -> {out}".format(
            case=case_name,
            seed=args.seed_mm,
            n=result["num_nodes"],
            e=result["num_elements"],
            f1=modal_summary.get("F1_hz"),
            d=modal_summary.get("mode1_verification", {}).get("dominant_direction"),
            vm=static_summary.get("max_mises_mpa"),
            p995=static_summary.get("p995_mises_mpa"),
            loc=static_summary.get("peak_location_type"),
            st=static_summary.get("critical_step"),
            tw=total_wall,
            out=out_json,
        )
    )


if __name__ == "__main__":
    main()
