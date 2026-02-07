"""
    this file contains the data of model
    config information to make the model dynamic
    with the help of model_loader
    
    (Here deterministic means that at low temperature value one answer 
    it will give their will be no imagination to it )
"""

MODEL_CONFIG = {
    "provider": "ollama",
    "model": "phi3:mini",
    "temperature": 0.5,   # low value = more deterministic
    "top_p": 0.9,
    "max_tokens": 512
}

MODEL_CONFIG_VERSION = "mc_v1"
