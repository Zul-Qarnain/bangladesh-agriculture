# TASK BRIEF — Correct Jute 2015-16 division balance — OpenCode Agent

You are the coding agent; supervisor gives instructions; YOU write all code.

## Problem
In `division_data.csv`, the **Jute 2015-16** division rows do not sum to the national row.
Current state:
| Division | production |
|---|---|
| Barishal | 62,602 |
| Chattogram | 90,203 |
| Dhaka | **2,976,965** ← WRONG (includes Mymensingh-division districts) |
| Khulna | 2,264,324 |
| Mymensingh | 572,455 |
| Rajshahi | 1,234,001 |
| Rangpur | 919,142 |
| Sylhet | 11,698 |
| **Sum** | **8,131,390** |
| **National** | **7,558,935** |

The Dhaka row (2,976,965) was computed before Mymensingh division existed as a separate row, so it already contains the four Mymensingh-division districts (Jamalpur 412,573 + Mymensingh 70,152 + Netrokona 45,655 + Sherpur 44,075 = 572,455).

## Required fix
- Set Dhaka production for Jute 2015-16 to **2,404,510** (= 2,976,965 − 572,455).
- Keep Mymensingh = 572,455.
- Verify: sum of all 8 divisions then equals national 7,558,935 (tolerance 0.5).
- Recompute/blank yield_per_acre accordingly (Dhaka yield = production/area if area present, else blank; area for Dhaka row already blank → keep blank).
- Confirm no other year/crop changed.

## Deliverables
- Updated `division_data.csv`
- `division_balance_report.txt` — before/after table + validation

## Constraints
- Work only in /home/admin/agri-dataset/. Nothing public. No invented values. UTF-8.
