# Agentic_AI_Demo

Prepare maintenance inspection reviews. See the [local implementation guide](local-app/README.md).

## How it works

Prepare maintenance inspection reviews. The local implementation supports prioritize observations and request human review, with optional local model summaries.

### Functional flow

```mermaid
flowchart TD
  I["Asset observations"] --> P["Severity filtering and task planning"]
  P --> O["Review queue and approval status"]
```

### Technical architecture

```mermaid
flowchart TD
  O["Asset observations"] --> S["Severity validation"]
  S --> P["Inspection task planner"]
  P --> Q["Human review queue"]
  P -. "Optional summary" .-> L["Local Ollama model"]
  L --> Q
```

| Component | Responsibility |
| --- | --- |
| Browser or CLI | Accept input and show results |
| Python planning workflow | Process the input |
| Optional local Ollama | Supply data or provide local storage |
| Human review remains required | Runtime boundary or constraint |

## Quick start

From local-app, run

```sh
python3 ui.py
# CLI: observations.json contains asset and severity fields
python3 app.py observations.json
```

Open http://127.0.0.1:7860 in your browser.

## Verification

Run `python3 test_app.py` from `local-app`.

## Limitations

The approval flag labels the review status. It does not authorize field work or execute maintenance. Model output may be inaccurate.

## Original project notes

# Multi-Agent System for Tower Maintenance using AI

## 📌 Overview
This project implements a **Multi-Agent System (MAS)** for **tower maintenance**, leveraging AI agents to diagnose and resolve infrastructure-related issues efficiently. It integrates multiple AI-powered specialized agents for analyzing **signal optimization, structural integrity, and power management** in telecom and electrical towers.

## 🚀 Features
- **Automated Issue Diagnosis**: AI-driven analysis of tower-related maintenance queries.
- **Specialized AI Agents**:
  - 📡 **Signal Optimization Agent** (Antenna alignment, frequency tuning, interference mitigation).
  - 🏗️ **Structural Integrity Agent** (Corrosion detection, wind damage assessment, foundation stress analysis).
  - ⚡ **Power Management Agent** (Energy efficiency, battery health monitoring, load balancing).
- **Spare Part Lookup**: Validates and tracks maintenance spare parts with expiry status.
- **Barcode Scanner**: Uses **OpenCV & Pyzbar** for quick scanning of spare parts.
- **Interactive Interface**: Built with **Gradio** for seamless user interaction.

## 🏗️ Architecture
The system follows a **multi-agent approach**, where each specialized AI agent processes maintenance queries independently. The **Maintenance Orchestrator** routes queries to the appropriate agent.

```
User Query -> Maintenance Orchestrator -> Specialized Agent -> AI-Generated Analysis & Recommendations
```

## 📥 Installation
### 🔧 Prerequisites
- Python 3.8+
- Jupyter Notebook
- OpenAI Gemini API Key (for AI agent queries)
- Required libraries: `gradio`, `opencv-python`, `numpy`, `pyzbar`, `google.generativeai`

### 💻 Setup
1. Clone the repository:
   ```sh
   git clone https://github.com/yourusername/multi-agent-tower-maintenance.git
   cd multi-agent-tower-maintenance
   ```
2. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```
3. Set up your OpenAI Gemini API key in `config.py`:
   ```python
   API_KEY = "your_api_key_here"
   ```
4. Run the Jupyter Notebook:
   ```sh
   jupyter notebook AI_agents.ipynb
   ```
5. Start the Gradio interface:
   ```sh
   python app.py
   ```

## 🛠️ Usage
1. Open the Gradio web interface.
2. Enter a maintenance query (e.g., "Signal fluctuation in rainy weather").
3. Select the relevant agent tab (Signal, Structural, or Power Management).
4. View AI-generated analysis and recommendations.
5. Scan spare part barcodes to check validity and expiry.

## 📊 Example Queries
- **Signal Optimization**: "Antenna misalignment detected, how to fix?"
- **Structural Integrity**: "Corrosion detected on tower joints, what are the risks?"
- **Power Management**: "Battery backup failure, what preventive measures?"

## 🏆 Future Enhancements
- **Real-time monitoring dashboard with Blazor & SignalR**
- **Predictive AI models for proactive maintenance**
- **Integration with IoT sensors for live data analysis**


## 🤝 Contributing
For contributions, create a pull request or reach out.

---
🚀 Developed with AI for smarter tower maintenance! 🌍
![Screenshot 2025-03-27 185820](https://github.com/user-attachments/assets/3f145474-cde1-4155-8018-5d75bd05c75a)

![Screenshot 2025-03-27 185835](https://github.com/user-attachments/assets/a1d1b85b-1447-40a1-8935-ad121063373d)

![Screenshot 2025-03-27 231907](https://github.com/user-attachments/assets/9515e733-9127-4065-870b-05fb81c85bc1)
![Screenshot 2025-03-27 224634](https://github.com/user-attachments/assets/e504e613-70f6-4e07-8772-1217e90ca2a7)
![Screenshot 2025-03-27 224625](https://github.com/user-attachments/assets/7c3e735b-dd47-47e2-8bdf-e67d563e3006)
![Screenshot 2025-03-27 224618](https://github.com/user-attachments/assets/1c3168c1-d24b-4626-94aa-3b62a395d2d1)
![Screenshot 2025-03-27 221927](https://github.com/user-attachments/assets/26b6485e-1a21-4149-bcbf-17e7d8ee52f5)
![Screenshot 2025-03-27 220031](https://github.com/user-attachments/assets/dc3b2db1-f5c6-4431-8000-aea5a910354c)
![Screenshot 2025-03-27 212622](https://github.com/user-attachments/assets/349e63c4-5def-4611-97f0-a03a3c138d33)
![Screenshot 2025-03-27 212556](https://github.com/user-attachments/assets/d642928f-c38f-4763-a652-b57fc6740da9)
![Screenshot 2025-03-27 212328](https://github.com/user-attachments/assets/1da529fc-7e80-495c-a0f5-6a7ebcab6d74)
![Screenshot 2025-03-27 210059](https://github.com/user-attachments/assets/db433a5f-d3cb-4c27-a0a3-dafdf984969f)
![Screenshot 2025-03-27 210025](https://github.com/user-attachments/assets/12a54c26-ecef-4c67-89e5-4691c54fdc17)
![Screenshot 2025-03-27 205905](https://github.com/user-attachments/assets/5c2eee77-ce5c-4d6a-9bc7-5a4b4e1a0e72)
![Screenshot 2025-03-27 205739](https://github.com/user-attachments/assets/a2c92791-e1b4-4884-afc0-138a141afef9)
![Screenshot 2025-03-27 205255](https://github.com/user-attachments/assets/b5e40d3c-6f98-48e4-b343-9ebbe872fcba)
![Screenshot 2025-03-27 202647](https://github.com/user-attachments/assets/76e9a048-2f76-404a-8a59-040bb2a9a383)
![Screenshot 2025-03-27 191104](https://github.com/user-attachments/assets/2e51ec36-fcfc-497e-82e4-7c5ea7147e04)
![Screenshot 2025-03-27 191003](https://github.com/user-attachments/assets/ce94a5d0-28c1-417a-8f63-968b1f92cfd7)
![Screenshot 2025-03-27 190954](https://github.com/user-attachments/assets/553c71fd-c3ef-4b23-91d1-bb9a42105ad5)
![Screenshot 2025-03-27 190944](https://github.com/user-attachments/assets/9471354e-b86a-4dec-a323-d898647e180b)
![Screenshot 2025-03-27 190931](https://github.com/user-attachments/assets/422b92c4-9136-413f-99da-3f9210622f50)
![Screenshot 2025-03-27 190923](https://github.com/user-attachments/assets/77bbd863-8d49-4a83-81ed-67960629410d)
![Screenshot 2025-03-27 190911](https://github.com/user-attachments/assets/926c54ec-3dc7-4352-88d2-4f2060bcd618)
![Screenshot 2025-03-27 190450](https://github.com/user-attachments/assets/64059ed7-bb37-435b-8887-be51fdcf7b03)
![Screenshot 2025-03-27 185847](https://github.com/user-attachments/assets/524d2780-92e5-43b0-b693-be26cdab0dd6)
![Screenshot 2025-03-27 234424](https://github.com/user-attachments/assets/135e6d0b-9f72-496f-adba-fdd8df7d08d0)
![Screenshot 2025-03-27 234349](https://github.com/user-attachments/assets/0df5eb06-9029-44eb-ab8f-20b2cd47341c)
![Screenshot 2025-03-27 232336](https://github.com/user-attachments/assets/a371aabd-db4c-4f4b-846c-1f50441068ff)
![Screenshot 2025-03-27 212744](https://github.com/user-attachments/assets/ec89b968-54e4-481e-b8e7-0a880690f049)
![Screenshot 2025-03-27 201624](https://github.com/user-attachments/assets/db597eef-b416-47a9-aa4c-da022bbf2bb1)
![Screenshot 2025-03-27 185835](https://github.com/user-attachments/assets/40779917-65e5-49ee-b68c-b2af71b6c67a)
![Screenshot 2025-03-27 234445](https://github.com/user-attachments/assets/f9440eef-3bb1-4a10-9d14-38dc233d96cb)
![Screenshot 2025-03-27 234824](https://github.com/user-attachments/assets/5e1eb9c2-fb49-49e3-a13d-e45cc6b42bee)
