import argparse
import io
from pathlib import Path
import tarfile
from tempfile import NamedTemporaryFile


ROOT = Path(__file__).resolve().parents[1]
SUBMISSION = Path("szn_ai_2027/hajek_martin")
ARCHIVE = Path("release/szn_ai_2027-hajek_martin.tar.xz")
FILES = (
    SUBMISSION / "task01/README.md",
    SUBMISSION / "task01/solution.py",
    SUBMISSION / "task02/README.md",
)


def build_archive() -> bytes:
    buffer = io.BytesIO()
    directories = sorted({parent for file in FILES for parent in file.parents if parent.parts})
    with tarfile.open(fileobj=buffer, mode="w:xz", format=tarfile.USTAR_FORMAT) as archive:
        for directory in directories:
            member = tarfile.TarInfo(directory.as_posix())
            member.type = tarfile.DIRTYPE
            member.mode = 0o755
            archive.addfile(member)

        for file in FILES:
            # Use the same line endings for Windows and Linux checkouts.
            content = (ROOT / file).read_bytes().replace(b"\r\n", b"\n")
            member = tarfile.TarInfo(file.as_posix())
            member.size = len(content)
            archive.addfile(member, io.BytesIO(content))
    return buffer.getvalue()


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the Seznam submission archive.")
    parser.add_argument("--check", action="store_true", help="Check the archive without changing it.")
    args = parser.parse_args()
    try:
        expected = build_archive()
        target = ROOT / ARCHIVE
        if args.check:
            if not target.is_file() or target.read_bytes() != expected:
                parser.exit(
                    1,
                    f"{ARCHIVE.as_posix()} is missing or stale. "
                    "Run python scripts/package_submission.py.\n",
                )
            print(f"{ARCHIVE.as_posix()} is up to date.")
            return

        target.parent.mkdir(exist_ok=True)
        pending = NamedTemporaryFile(dir=target.parent, delete=False)
        temporary_path = Path(pending.name)
        try:
            with pending:
                pending.write(expected)
            temporary_path.replace(target)
        finally:
            temporary_path.unlink(missing_ok=True)
        print(ARCHIVE.as_posix())
    except OSError as error:
        parser.exit(1, f"Could not package the submission: {error}\n")


if __name__ == "__main__":
    main()
