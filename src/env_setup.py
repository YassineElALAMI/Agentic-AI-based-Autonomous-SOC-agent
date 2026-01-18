import gymnasium as gym
from gymnasium import spaces
import numpy as np
from sentence_transformers import SentenceTransformer

class AlertEmbedder:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        print(f"Loading embedding model: {model_name}...")
        self.model = SentenceTransformer(model_name)

    def encode(self, text):
        return self.model.encode(text, normalize_embeddings=True)

# We mostly need this class to ensure the environment structure is identical
# even if we don't use the full training loop during the demo.
class SOCEnv(gym.Env):
    def __init__(self, embedder):
        super().__init__()
        self.embedder = embedder
        
        # Action: 0=Ignore, 1=Investigate, 2=Escalate, 3=Block
        self.action_space = spaces.Discrete(4)

        # Observation: 4 structured features + 384 embedding dims = 388
        self.observation_space = spaces.Box(
            low=-1.0, high=1.0, shape=(388,), dtype=np.float32
        )