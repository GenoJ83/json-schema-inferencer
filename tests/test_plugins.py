from src.plugins.registry import ExtensionPluginRegistry

def test_plugin_dispatch():
    reg = ExtensionPluginRegistry()
    reg.register("on_complete", lambda: "ack")
    assert reg.dispatch("on_complete") == ["ack"]
