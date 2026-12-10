"""
Keep only the frames in original_frames_final that also exist in bg_sub_frames_final.
Any frame in original_frames_final with no matching filename in bg_sub_frames_final is deleted.

Usage:
    python sync_original_with_bg.py            # dry run, just prints what would be deleted
    python sync_original_with_bg.py --apply     # actually deletes the files
"""

import argparse
from pathlib import Path

ORIGINAL_DIR = Path("original_frames_final")
BG_SUB_DIR = Path("bg_sub_frames_final")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true", help="Actually delete files (default is dry run)")
    args = parser.parse_args()

    bg_sub_names = {p.name for p in BG_SUB_DIR.iterdir() if p.is_file()}

    original_files = [p for p in ORIGINAL_DIR.iterdir() if p.is_file()]
    to_delete = [p for p in original_files if p.name not in bg_sub_names]

    print(f"original_frames_final: {len(original_files)} files")
    print(f"bg_sub_frames_final:    {len(bg_sub_names)} files")
    print(f"To delete:              {len(to_delete)} files")

    if not args.apply:
        print("\nDry run — no files deleted. Re-run with --apply to actually delete them.")
        for p in to_delete[:20]:
            print("  would delete:", p.name)
        if len(to_delete) > 20:
            print(f"  ... and {len(to_delete) - 20} more")
        return

    deleted = 0
    for p in to_delete:
        p.unlink()
        deleted += 1

    print(f"\nDeleted {deleted} files from original_frames_final.")


if __name__ == "__main__":
    main()
