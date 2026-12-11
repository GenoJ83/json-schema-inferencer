from typing import Dict, List


class ShellCompletionGenerator:
    """Generates Bash, Zsh, and Fish autocomplete scripts from a CLI command specification."""

    def __init__(self, binary_name: str, subcommands: Dict[str, List[str]]) -> None:
        self.binary_name = binary_name
        self.subcommands = {k: list(v) for k, v in subcommands.items()}

    def generate(self, shell: str) -> str:
        sh = shell.lower().strip()
        if sh == "bash":
            return self._bash()
        if sh == "zsh":
            return self._zsh()
        if sh == "fish":
            return self._fish()
        raise ValueError(f"Unsupported shell: {shell}")

    def _bash(self) -> str:
        cmds = " ".join(sorted(self.subcommands.keys()))
        cases = []
        for cmd, flags in sorted(self.subcommands.items()):
            f_str = " ".join(flags)
            cases.append(f'        {cmd}) COMPREPLY=( $(compgen -W "{f_str}" -- "$cur") ) ;;')
        case_block = "\n".join(cases)
        fn = self.binary_name.replace("-", "_")
        return (
            f"_{fn}_completions() {{\n"
            f'    local cur="${{COMP_WORDS[COMP_CWORD]}}"\n'
            f'    local sub="${{COMP_WORDS[1]}}"\n'
            f"    if [[ $COMP_CWORD -eq 1 ]]; then\n"
            f'        COMPREPLY=( $(compgen -W "{cmds}" -- "$cur") )\n'
            f"        return\n"
            f"    fi\n"
            f'    case "$sub" in\n'
            f"{case_block}\n"
            f"    esac\n"
            f"}}\n"
            f"complete -F _{fn}_completions {self.binary_name}\n"
        )

    def _zsh(self) -> str:
        lines = [f"#compdef {self.binary_name}", f"_{self.binary_name.replace('-', '_')}() {{", "  local -a commands", "  commands=("]
        for cmd in sorted(self.subcommands.keys()):
            lines.append(f"    '{cmd}:{cmd} subcommand'")
        lines.extend(["  )", "  _describe 'command' commands", "}", f"compdef _{self.binary_name.replace('-', '_')} {self.binary_name}"])
        return "\n".join(lines) + "\n"

    def _fish(self) -> str:
        lines = []
        for cmd, flags in sorted(self.subcommands.items()):
            lines.append(f"complete -c {self.binary_name} -n '__fish_use_subcommand' -a '{cmd}'")
            for flag in flags:
                clean = flag.lstrip("-")
                lines.append(f"complete -c {self.binary_name} -n '__fish_seen_subcommand_from {cmd}' -l '{clean}'")
        return "\n".join(lines) + "\n"
