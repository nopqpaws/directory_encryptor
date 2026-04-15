from dataclasses import dataclass
from pathlib import Path
import logging

from crypto.encrypt_file import encrypt_file
from util.secure_delete import shred

log = logging.getLogger(__name__)


@dataclass(slots=True)
class EncryptWorker:
    """
    Represents a single file encryption task.

    This object is intentionally lightweight:
    - It holds the parameters needed for encryption.
    - It is callable, so it can be submitted directly to ThreadPoolExecutor.
    - It performs one unit of work: encrypt a file and securely delete the original.
    """
    file_path: Path
    key: bytes
    quiet: bool
    dry_run: bool
    fast_delete: bool  # If True, use fast delete instead of secure overwrite

    def __call__(self) -> Path | None:
        """
        Execute the encryption task.

        Steps:
        1. If dry-run mode is enabled, log the action and exit.
        2. Encrypt the file using AES‑GCM.
        3. Verify the output file exists.
        4. Securely delete the original file.
        5. Log success or errors.
        """
        try:
            if self.dry_run:
                if not self.quiet:
                    log.info("DRY-RUN: would encrypt %s", self.file_path)
                return None

            # Perform encryption (must return a Path)
            output_path = encrypt_file(self.file_path, self.key)

            # Verify output exists
            if not output_path.exists():
                log.error("Encryption failed, output missing for %s", self.file_path)
                return None

            # Delete original
            shred(self.file_path, fast=self.fast_delete)

            if not self.quiet:
                log.info("Encrypted %s", self.file_path)

            return output_path

        except Exception as exc:
            log.error("Failed to encrypt %s: %s", self.file_path, exc)
            return None