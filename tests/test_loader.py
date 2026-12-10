from surveillance.config import load_config


def test_default_configs_load_and_are_safe():
    cfg = load_config("configs", ".env.example")
    assert cfg.ai.device == "cpu"
    assert not cfg.ai.enabled
    assert all(not c.enabled for c in cfg.cameras)
