import os

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "soc_agent_v3_robust_memory_FINAL.zip")

# Action Definitions
SOC_ACTIONS = {
    0: "IGNORE",
    1: "INVESTIGATE",
    2: "ESCALATE",
    3: "BLOCK"
}

# Colors for Terminal Output
class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    RESET = '\033[0m'
    BOLD = '\033[1m'