# CLI Profiles, Shell Completions & Structural Diffs

The `src/shell_kit/` package improves terminal ergonomics and CI scripting predictability.

## Features
- **`ShellCompletionGenerator`**: Generates Bash, Zsh, and Fish tab-completion scripts.
- **`ProfileManager`**: Supports multi-environment CLI profiles with `extends` inheritance and cycle detection.
- **`StructuredDiffRenderer`**: Computes dot-path diffs across nested dictionaries with human-readable `+`/`-`/`~` terminal output.
- **`ExitCodeRegistry`**: Standardizes exit codes (`0`, `64`, `65`, `78`, `124`) and structured JSON error payloads.
