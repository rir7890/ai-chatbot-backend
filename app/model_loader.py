
def load_model_config(version: str):
    if version == "mc_v1":
        from app.model_configs.v1 import MODEL_CONFIG, MODEL_CONFIG_VERSION
        return MODEL_CONFIG, MODEL_CONFIG_VERSION

    raise ValueError(f"Unknown model config version: {version}")
