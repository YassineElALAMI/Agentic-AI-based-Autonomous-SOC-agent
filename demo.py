import numpy as np
import time
from collections import deque
from stable_baselines3 import PPO
from src.env_setup import AlertEmbedder
from src.config import SOC_ACTIONS, MODEL_PATH, Colors

# --- Helper to manage the Frame Stacking (Crucial!) ---
class FrameStacker:
    def __init__(self, input_shape=(388,), n_stack=4):
        self.n_stack = n_stack
        self.input_shape = input_shape
        # Create a buffer of zeros
        self.frames = deque([np.zeros(input_shape) for _ in range(n_stack)], maxlen=n_stack)

    def update(self, obs):
        self.frames.append(obs)
        # Concatenate frames to match the shape (1552,) expected by the model
        return_(np.concatenate(list(self.frames)).astype(np.float32))

    def reset(self):
        self.frames = deque([np.zeros(self.input_shape) for _ in range(self.n_stack)], maxlen=self.n_stack)

def get_color_for_action(action_name):
    if action_name == "BLOCK": return Colors.RED
    if action_name == "INVESTIGATE": return Colors.YELLOW
    return Colors.GREEN

def main():
    print(f"{Colors.BOLD}Initializing Autonomous SOC Agent...{Colors.RESET}")
    
    # 1. Load Components
    embedder = AlertEmbedder()
    try:
        model = PPO.load(MODEL_PATH)
        print(f"{Colors.GREEN}Successfully loaded model from {MODEL_PATH}{Colors.RESET}")
    except FileNotFoundError:
        print(f"{Colors.RED}Error: Model file not found in 'models/' folder!{Colors.RESET}")
        return

    # 2. Initialize Frame Stacker
    # The model expects 4 stacked frames of 388 features = 1552 inputs
    stacker = FrameStacker(input_shape=(388,), n_stack=4)

    # 3. Define Demo Scenarios
    scenarios = [
        # (Text, Severity, IP_Reputation)
        ("Normal user login from known device", 0.1, 0.0),
        ("Backup process completed successfully", 0.0, 0.0),
        ("Multiple failed SSH login attempts from external IP", 0.6, 0.8),
        ("Suspicious PowerShell execution detected", 0.7, 0.5),
        ("Ransomware encryption signature detected on file server", 0.95, 0.9),
        ("Data exfiltration to blacklisted IP address", 0.9, 1.0),
    ]

    print(f"\n{Colors.BOLD}{'INCOMING ALERT':<60} | {'AGENT ACTION':<15}{Colors.RESET}")
    print("=" * 80)

    # 4. Run the Demo Loop
    for text, severity, ip_rep in scenarios:
        # Simulate preprocessing (identical to training)
        structured_features = np.array([severity, ip_rep, 0.5, 0.5], dtype=np.float32)
        text_embedding = embedder.encode(text)
        
        # Combine
        single_obs = np.concatenate([structured_features, text_embedding])
        
        # STACK the observation (feed it 4 times or push to history)
        # For a single-shot demo, we can just fill the stack with the current alert
        # so the agent sees "this alert happening now" across its memory.
        stacker.reset() # Clear old history
        for _ in range(4): 
            stacked_obs = stacker.update(single_obs)

        # Predict
        action, _ = model.predict(stacked_obs, deterministic=True)
        action_name = SOC_ACTIONS[int(action)]
        
        # Display
        color = get_color_for_action(action_name)
        print(f"{text:<60} | {color}{action_name}{Colors.RESET}")
        
        # Small delay for dramatic effect
        time.sleep(1.5)

    print("=" * 80)
    print("Demo Completed.")

if __name__ == "__main__":
    main()