"""Export installed YARG setlist and song names to text files.

Set ``YARG_FOLDER`` below or pass ``--yarg-folder`` when running the script.
Pass ``--additional-song-folder`` to include folders named ``artist - song``.
"""

import argparse
from pathlib import Path


YARG_FOLDER = Path(r"D:\Games\YARG\Setlists")
OUTPUT_FOLDER = Path(__file__).resolve().parent / "output"


def collect_names(
    yarg_folder: Path,
    additional_song_folder: Path | None = None,
) -> tuple[list[str], list[str]]:
    setlists = []
    songs = []

    for setlist_folder in sorted(yarg_folder.iterdir(), key=lambda path: path.name.casefold()):
        if not setlist_folder.is_dir():
            continue

        tag_file = setlist_folder / "tag.txt"
        if tag_file.is_file():
            setlists.append(tag_file.read_text(encoding="utf-8-sig").strip())

        installation_folder = setlist_folder / "installation"
        if not installation_folder.is_dir():
            continue

        for song_file in sorted(
            installation_folder.glob("*.yargsong"),
            key=lambda path: path.name.casefold(),
        ):
            filename = song_file.stem
            songs.append(filename)

    if additional_song_folder is not None:
        for folder in sorted(
            additional_song_folder.iterdir(),
            key=lambda path: path.name.casefold(),
        ):
            if not folder.is_dir():
                continue
            artist, separator, song = folder.name.partition(" - ")
            if separator and artist.strip() and song.strip():
                songs.append(folder.name)

    return setlists, songs


def format_names(names: list[str]) -> str:
    return "\n".join(names) + ("\n" if names else "")


def main() -> None:
    parser = argparse.ArgumentParser(description="Export installed YARG setlists and song names.")
    parser.add_argument(
        "--yarg-folder",
        type=Path,
        default=YARG_FOLDER,
        help="folder containing the setlist directories (also configurable in the script)",
    )
    parser.add_argument(
        "--additional-song-folder",
        type=Path,
        help="folder containing song subfolders named 'artist - song'",
    )
    args = parser.parse_args()

    if not args.yarg_folder.is_dir():
        parser.error(f"YARG folder does not exist or is not a directory: {args.yarg_folder}")
    if args.additional_song_folder is not None and not args.additional_song_folder.is_dir():
        parser.error(
            "Additional song folder does not exist or is not a directory: "
            f"{args.additional_song_folder}"
        )

    setlists, songs = collect_names(args.yarg_folder, args.additional_song_folder)
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
    (OUTPUT_FOLDER / "setlists.txt").write_text(format_names(setlists), encoding="utf-8")
    (OUTPUT_FOLDER / "songs.txt").write_text(format_names(songs), encoding="utf-8")


if __name__ == "__main__":
    main()