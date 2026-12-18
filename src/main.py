import os
from pathlib import Path

def main():
    # Clearing Public dir to prepare for new web files
    clear_dir_content("public")
    # Copying Files from Static to Public
    copyandmove_dir_contents("static", "public")

    
def clear_dir_content(dir_relative_path: str):
    dir_to_clear = Path(dir_relative_path)
    if not dir_to_clear.exists():
        return
    dir_content = list(dir_to_clear.rglob("*"))
    dir_content = sorted(dir_content, key=lambda x: len(x.parts), reverse=True)
    empty_dirs: list[Path] = []
    for path in dir_content:
        if path.is_file() or path.is_symlink():
            os.unlink(path)
        else:
            empty_dirs.append(path)
    for path in empty_dirs:
        os.rmdir(path)
    os.rmdir(dir_to_clear)

def copyandmove_dir_contents(source_dir: str, target_dir: str):
    path = Path(source_dir)
    if not path.exists():
        raise Exception("Provided Source Directory does not Exist")
    destination = Path(target_dir)
    path.copy(destination)

if __name__ == "__main__":
    main()