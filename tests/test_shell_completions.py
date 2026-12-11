import pytest
from src.shell_kit.completions import ShellCompletionGenerator


def test_shell_completions_bash_zsh_fish():
    gen = ShellCompletionGenerator("devtool", {"scan": ["--strict", "--format"], "diff": ["--baseline"]})
    bash = gen.generate("bash")
    assert "complete -F _devtool_completions devtool" in bash
    assert "--strict" in bash

    zsh = gen.generate("zsh")
    assert "#compdef devtool" in zsh
    assert "'scan:scan subcommand'" in zsh

    fish = gen.generate("fish")
    assert "complete -c devtool" in fish
    assert "-l 'baseline'" in fish

    with pytest.raises(ValueError):
        gen.generate("powershell")
