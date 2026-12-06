from .models import Document
from pathlib import Path
from typing import List

# TO DO : WE NEED TO REDESING AND CORRECT SOME FUNCTIONS. AND ENHANCE THE ARCH
# WHAT DONE: Building the main structer. Updating and correcting internal functions. 
# PENDING - TASK: FIX LOADER, AND MAINTAINE THE LOAD ORCHESTRATOR.
class DocumentLoader:
    """Main Ochestrator."""

    def __init__(self, root_path: Path, project_root: Path) -> None:
        self.root_path = root_path.resolve()
        self.project_root = project_root.resolve()
        self.ALLOWED_EXTENTIONS = {".py", ".md", ".txt"}

        if not self.root_path.is_dir() or not self.project_root.is_dir():
            raise ValueError("DocumentLoader: invalid root/project path!")

    def _discover_files(self) -> List[Path]:
        return sorted(
            f for f in self.root_path.rglob("*")
            if f.is_file() and f.suffix in self.ALLOWED_EXTENTIONS
        )

    def _is_valid_file(self, path: Path) -> bool:
        return (
            not path.is_symlink()
            and path.is_file()
            and path.suffix.lower in self.ALLOWED_EXTENTIONS
        )

    def _load_file(self, path: Path) -> Document | None:
        path = path.resolve()
        path = path.relative_to(self.project_root)

        try:
            with open(path, encoding='utf-8', newline="") as file:
                full_data = file.read()
                if not full_data.strip():
                    raise ValueError("Empty file not allowed")
                return Document(file_path=path, content=full_data)
        except (UnicodeDecodeError, OSError) as e:
            raise ValueError(f"File open err: {e}")
        return None



    def load(self) -> List[Document]:
        pass
