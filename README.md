# Agentic AI-based Autonomous SOC Agent

## 📋 Project Overview

This project implements an **Autonomous Security Operations Center (SOC) Agent** powered by Agentic AI and Deep Reinforcement Learning (DRL). The agent is designed to automatically analyze security alerts, assess their severity, and take intelligent actions to respond to cyber threats in real-time.

The system combines **deep learning embeddings** for natural language understanding of alert descriptions with **reinforcement learning** (specifically PPO - Proximal Policy Optimization) to make intelligent security decisions.

---

## 🎯 Key Features

- **Intelligent Alert Analysis**: Uses SentenceTransformers for semantic understanding of security alert text
- **Autonomous Decision Making**: PPO-based model trained on security scenarios to decide optimal actions
- **Real-time Response**: Evaluates severity and IP reputation scores to prioritize threats
- **Frame Stacking Memory**: Implements temporal context awareness using frame stacking (4-frame history)
- **Multi-feature Processing**: Combines structured features (severity, IP reputation) with text embeddings for comprehensive alert understanding
- **Color-coded Output**: Terminal-friendly colored output for easy alert visualization

---

## 🔧 Tech Stack

### Dependencies
- **gymnasium** - RL environment framework
- **stable-baselines3** - PPO reinforcement learning implementation
- **sentence-transformers** - Text embedding model for semantic understanding
- **numpy** - Numerical computation
- **shimmy** - Gym compatibility utilities
- **torch** - Deep learning framework (required by sentence-transformers)

### Core Technologies
- **Reinforcement Learning**: PPO (Proximal Policy Optimization)
- **NLP**: Sentence Transformers (all-MiniLM-L6-v2 model)
- **Deep Learning**: PyTorch-based embeddings
- **Environment Framework**: Gymnasium (successor to OpenAI Gym)

---

## 📁 Project Structure

```
Agentic AI-based Autonomous SOC agent/
├── demo.py                          # Main demo script - runs the agent on sample alerts
├── requirements.txt                 # Python dependencies
├── src/
│   ├── __init__.py                  # Package initialization (empty)
│   ├── config.py                    # Configuration constants and paths
│   ├── env_setup.py                 # Environment and embedding setup
│   └── __pycache__/                 # Python cache directory
├── models/
│   └── soc_agent_v3_robust_memory_FINAL.zip  # Trained PPO model
├── notebook/
└── .gitignore                       # Git ignore configuration

```

---

## 📄 File Descriptions

### `demo.py`
The main executable script that demonstrates the agent's capabilities.

**Key Components:**
- **FrameStacker**: Implements temporal memory by stacking 4 consecutive alert observations
  - Input shape: 388 features per frame
  - Total stacked input: 1552 features (4 × 388)
  - Uses a deque for efficient rolling buffer management

- **Main Functionality**:
  - Loads the pre-trained PPO model from `models/soc_agent_v3_robust_memory_FINAL.zip`
  - Initializes the AlertEmbedder for text-to-vector conversion
  - Runs 6 demo scenarios with varying severity levels
  - Displays colored terminal output for alert decisions

- **Demo Scenarios**:
  1. Normal user login (severity: 0.1, IP reputation: 0.0) → Expected: IGNORE
  2. Successful backup (severity: 0.0, IP reputation: 0.0) → Expected: IGNORE
  3. Failed SSH attempts (severity: 0.6, IP reputation: 0.8) → Expected: INVESTIGATE
  4. Suspicious PowerShell (severity: 0.7, IP reputation: 0.5) → Expected: ESCALATE
  5. Ransomware detected (severity: 0.95, IP reputation: 0.9) → Expected: BLOCK
  6. Data exfiltration (severity: 0.9, IP reputation: 1.0) → Expected: BLOCK

### `requirements.txt`
Specifies all Python package dependencies needed to run the project.

### `src/config.py`
Configuration module containing:
- **Paths**: BASE_DIR and MODEL_PATH for the trained agent
- **Actions**: SOC_ACTIONS dictionary mapping action IDs to human-readable actions
  - 0: IGNORE
  - 1: INVESTIGATE
  - 2: ESCALATE
  - 3: BLOCK
- **UI**: Colors class for terminal output formatting (GREEN, YELLOW, RED, BOLD, RESET)

### `src/env_setup.py`
Environment setup and embedding configuration:

- **AlertEmbedder Class**:
  - Loads the "all-MiniLM-L6-v2" sentence transformer model
  - Converts alert text descriptions into 384-dimensional normalized embeddings
  - Used for semantic understanding of alert content

- **SOCEnv Class**:
  - Gymnasium-compatible environment for RL training
  - Discrete action space: 4 actions (IGNORE, INVESTIGATE, ESCALATE, BLOCK)
  - Observation space: Box [−1, 1] with shape (388,)
    - 4 structured features: [severity, IP_reputation, feature3, feature4]
    - 384 embedding dimensions from text encoder

### `src/__init__.py`
Empty package initialization file.

### `.gitignore`
Git configuration that ignores the `papers/` directory (research references).

### `models/soc_agent_v3_robust_memory_FINAL.zip`
The trained PPO agent model compressed format:
- Pre-trained on security alert scenarios
- Implements robust memory mechanisms for temporal awareness
- Ready for deployment in production SOC systems
- Compressed size: ~1.5MB+ (uncompressed model with additional components)

### `papers/` directory
Research references including:
- DRL for Cyber Security.pdf
- L2M-AID.pdf
- LLMs in the SOC.pdf
- LLMS&RL.pdf
- pre-requires.pdf
- The Evolution of Agentic AI in Cybersecurity.pdf

---

## 🚀 How to Run

### Prerequisites
Ensure Python 3.8+ is installed.

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd "Agentic AI-based Autonomous SOC agent"
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Demo

Execute the demo script:
```bash
python demo.py
```

**Expected Output:**
```
Initializing Autonomous SOC Agent...
Successfully loaded model from models/soc_agent_v3_robust_memory_FINAL.zip
Loading embedding model: all-MiniLM-L6-v2...

INCOMING ALERT                                       | AGENT ACTION
================================================================================
Normal user login from known device                  | IGNORE
Backup process completed successfully               | IGNORE
Multiple failed SSH login attempts from external IP | INVESTIGATE
Suspicious PowerShell execution detected            | ESCALATE
Ransomware encryption signature detected on file ser| BLOCK
Data exfiltration to blacklisted IP address         | BLOCK
================================================================================
Demo Completed.
```

---

## 🧠 Architecture

### Observation Space (388 dimensions)
```
[Structured Features (4)] + [Text Embeddings (384)] = 388-dimensional vector

Structured Features:
  - Severity Score: 0.0 (benign) to 1.0 (critical)
  - IP Reputation: 0.0 (clean) to 1.0 (blacklisted)
  - Feature 3: Reserved
  - Feature 4: Reserved

Text Embeddings:
  - Converted using "all-MiniLM-L6-v2" model
  - Normalized to unit vectors
  - 384-dimensional semantic representation
```

### Temporal Memory via Frame Stacking
```
Frame Stack:
[Alert_t-3] → [Alert_t-2] → [Alert_t-1] → [Alert_t]
     ↓            ↓            ↓            ↓
  388 dims    388 dims     388 dims     388 dims
     └────────────┴────────────┴────────────┘
                     ↓
              Concatenated (1552 dims)
                     ↓
                 PPO Model Input
```

### Action Space (4 discrete actions)
```
0: IGNORE     - No threat, routine operation
1: INVESTIGATE - Suspicious activity, requires investigation
2: ESCALATE  - High priority threat, escalate to senior analysts
3: BLOCK     - Critical threat, immediate action needed
```

### Model: PPO (Proximal Policy Optimization)
- **Algorithm**: Proximal Policy Optimization v2
- **Framework**: Stable-Baselines3
- **Training Approach**: Supervised learning on labeled security scenarios
- **Memory Type**: Temporal awareness through frame stacking
- **Robustness**: Version 3 with robust memory mechanisms

---

## 📊 Use Cases

1. **Automated Alert Triage**: Quickly categorize incoming alerts by severity
2. **Incident Response**: Prioritize which threats need immediate attention
3. **SOC Analyst Support**: Assist security teams in decision-making
4. **Threat Intelligence Integration**: Combine structured threat data with semantic understanding
5. **24/7 Monitoring**: Continuous autonomous threat assessment

---

## 🔐 Security Considerations

- The model is trained on realistic SOC scenarios
- Frame stacking provides temporal context awareness
- Combines both semantic (text) and structured (numerical) features
- Designed for real-time performance in production SOC environments
- Can be fine-tuned on organization-specific threat data

---

## 📚 Referenced Research

The project is grounded in recent research on:
- Deep Reinforcement Learning for Cybersecurity
- Large Language Models in SOC operations
- AI-driven threat intelligence
- Agentic AI systems for autonomous decision-making

See `papers/` directory for detailed references.

---

## 🛠️ Future Enhancements

- Multi-agent coordination for large-scale SOC operations
- Integration with SIEM systems (Splunk, ELK Stack, etc.)
- Fine-tuning on organization-specific threat data
- Explainability improvements (SHAP, attention visualization)
- Real-time model updates via feedback loops
- Support for additional alert types and threat vectors

---

## 📝 Notes

- The model requires tensor shape (1552,) - ensure frame stacking is properly applied
- Text embeddings are normalized; structured features are scaled to [0, 1]
- The demo uses 1.5-second delays between alerts for readability
- Frame stacking is crucial for the model to function correctly (not optional)

---

## 👤 Author Notes

This project represents a cutting-edge approach to autonomous cybersecurity response, combining:
- **Agentic AI**: Autonomous decision-making agents
- **Deep Reinforcement Learning**: Learning from security scenarios
- **Natural Language Processing**: Understanding threat descriptions
- **Temporal Awareness**: Maintaining context through frame stacking

The system is production-ready for SOC integration and can significantly improve incident response times while reducing analyst workload.
