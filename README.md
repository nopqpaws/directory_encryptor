# AES-256 Directory Encryption Tool (Python)
A cross-platform directory encryption/decryption tool built around AES-256-GCM.

---

## Why This Project Exists

This was the second implementation of this tool, after Java. I switched to Python mainly for speed. Java's standard encryption library was noticeably slower, and Python's `cryptography` package (OpenSSL under the hood) made this project run over 50% faster in my test environment. The project's architecture is eerily similar to my Java version, just faster and easier to run without a JVM.

---

## Features
- AES-256-GCM encryption/decryption with per-file IVs and auth tags
- Recursive directory encryption with a fixed thread pool
- Resume mode: skips already-processed files
- Dry-run mode: previews actions without touching disk
- Quiet mode: suppresses non-error output
- Secure deletion of originals after successful encryption
- Cross-platform (Windows, macOS, Linux)
- Full pytest suite

---

## Installation
```bash
git clone https://github.com/nopqpaws/aes_dir_encryptor
cd directory_encryptor
pip install -r requirements.txt
```

---

## Quick Start

### Generate a key
```bash
python3 main.py --new-key keyfile.bin
```

### Generate a password-protected key
```bash
python3 main.py --new-key keyfile.bin --password asdfasdf123
```

### Encrypt a folder
```bash
python3 main.py --encrypt keyfile.bin /path/to/folder
```

### Encrypt a folder with a password-protected key
```bash
python3 main.py --encrypt keyfile.bin /path/to/folder --password asdfasdf123
```

### Decrypt a folder
```bash
python3 main.py --decrypt keyfile.bin /path/to/folder
```

---

## Command-Line Options
```
--encrypt            encrypt a directory
--decrypt            decrypt a directory
--new-key            generate a new AES-256 key
--password           encrypt/decrypt the key file
--resume             skip already-processed files
--dry-run            simulate without modifying files
--quiet              suppress non-error output
--threads N          override thread count
--fast-delete        use fast delete instead of secure overwrite
```

---

## Project Structure

<details><summary>Click to expand</summary>
<br>

```
directory_encryptor/
├── directory/
│   ├── encrypt_directory.py
│   ├── decrypt_directory.py
│   └── config.py
├── workers/
│   ├── encrypt_worker.py
│   └── decrypt_worker.py
├── crypto/
│   ├── aes_gcm.py
│   ├── key_manager.py
│   └── secure_delete.py
├── util/
│   ├── extensions.py
│   └── logging_config.py
├── tests/
└── main.py
```

</details>

---

## Testing
```bash
pytest -q
```
