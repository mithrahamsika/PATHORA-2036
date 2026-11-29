<div align="center">
  <img src="PATHORA_Official_Logo.png" alt="PATHORA Official Logo" width="350">
</div>

---
# PATHORA
### AI-Powered Healthcare Coordination Platform

**Making the journey from screening to follow-up care more connected, transparent and accountable.**

PATHORA is a healthcare coordination prototype designed to help healthcare teams understand why patients miss recommended follow-up care and organise appropriate support to help them reconnect with care.

At its core is **TRACE-Care — Transparent Recovery & Action Coordination Engine for Care**, combining AI-assisted barrier identification, explainable recommendations and human-supervised care coordination.

**Developed by PATHORA | HealthTech Innovation Prototype | 2026**

---

## 1. The Problem

A healthcare screening is only one step in a patient's care journey.

Many patients face difficulties completing the follow-up care recommended after screening. These barriers may include:

- Transportation difficulties
- Financial constraints
- Language differences
- Appointment unavailability
- Fear, anxiety or uncertainty
- Communication difficulties

Healthcare teams may know that a patient has missed follow-up care, but identifying the reason and coordinating the next appropriate action can be challenging.

The result is a gap between screening and completed follow-up care.

## 2. Our Solution

PATHORA aims to help close this gap through a connected healthcare coordination workflow.

Using TRACE-Care, healthcare teams can:

1. Register and maintain patient screening records.
2. Identify barriers affecting follow-up care.
3. Use AI assistance to analyse barrier descriptions.
4. Generate understandable operational recommendations.
5. Review and approve or reject recommendations.
6. Assign approved actions to responsible staff.
7. Track interventions and follow-up outcomes.
8. Monitor progress through analytics and an audit trail.

The objective is simple: move beyond identifying missed follow-ups and help coordinate the actions needed to address them.

## 3. What Makes PATHORA Different?

PATHORA combines multiple operational steps into one coordinated workflow.

**AI-assisted barrier identification**

Gemini AI analyses submitted barrier descriptions and assists in identifying the relevant barrier category and an understandable explanation.

**Explainable recommendations**

The platform provides operational suggestions with reasons rather than presenting recommendations as unexplained decisions.

**Human-in-the-loop supervision**

Healthcare staff retain responsibility for reviewing, approving or rejecting recommendations.

**Action accountability**

Approved interventions can be assigned and tracked through their progress.

**Connected follow-up monitoring**

Patient records, barriers, interventions and follow-up outcomes are connected through the care coordination workflow.

## 4. Key Features

| Module | Function |
|---|---|
| Patient Registration | Register screening and patient information |
| Patient Records | View and manage patient records |
| AI-Assisted Barrier Identification | Analyse descriptions and identify possible barriers |
| Recommendation Engine | Generate operational recommendations and reasons |
| Case Management | Review recommendations and manage cases |
| Staff Assignment | Allocate approved actions |
| Intervention Tracking | Monitor intervention progress |
| Follow-Up Tracking | Record follow-up status and outcomes |
| Analytics Dashboard | Monitor operational progress and workflow metrics |
| Care Pathway Monitoring | View the patient's coordination journey |
| Audit Trail | Maintain a record of workflow activities |
## Application Preview

### PATHORA Dashboard
![PATHORA Dashboard](screenshots/dashboard.png)

### AI-Powered Barrier Identification
![AI Barrier Identification](screenshots/ai-barrier-identification.png)


## System Architecture

```mermaid
flowchart TD
    A["Healthcare Staff"] --> B["PATHORA Interface - Streamlit"]

    B --> C["Patient Registration"]
    B --> D["Patient Records"]
    B --> E["AI Barrier Identification"]
    B --> F["Case Management"]
    B --> G["Follow-Up Tracking"]

    E --> H["Google Gemini API"]
    H --> I["Barrier Identification Results"]
    I --> J["Recommendation Engine - Explainable Rules"]

    J --> K["Human Review - Approve or Reject"]
    K --> L["Staff Assignment and Intervention Tracking"]

    C --> M[("SQLite Database")]
    D --> M
    K --> M
    L --> M
    G --> M

    M --> N["Analytics Dashboard"]
    M --> O["Audit Trail"]
```

## 5. How PATHORA Works

Patient Registration  
↓  
Barrier Description  
↓  
AI-Assisted Barrier Identification  
↓  
Explainable Operational Recommendation  
↓  
Human Review and Approval  
↓  
Staff Assignment  
↓  
Intervention Progress Tracking  
↓  
Patient Follow-Up Monitoring  
↓  
Analytics and Audit Trail

## 6. AI Integration

PATHORA integrates Google's Gemini API to assist with barrier identification.

The AI component helps interpret a patient's submitted barrier description and identify a relevant barrier category with a supporting explanation.

For example:

**Input:**  
"The patient cannot attend the appointment because travelling to the hospital is too expensive."

**AI-assisted identification:**  
Transport Difficulty

**Explanation:**  
The patient may be unable to attend follow-up due to transportation access difficulties.

The resulting information supports the care coordination workflow. Recommendations remain subject to human review and approval.

The application also includes fallback handling for situations where AI assistance is unavailable.

## 7. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and workflow processing |
| Streamlit | Interactive application interface |
| Google Gemini API | AI-assisted barrier identification |
| SQLite | Local database |
| Pandas | Data processing and analytics |
| Git & GitHub | Version control and project hosting |

## 8. System Architecture

Streamlit Application Interface  
↓  
Patient and Care Coordination Modules  
↓  
AI-Assisted Barrier Identification  
↓  
Recommendation and Workflow Logic  
↓  
Human Approval and Staff Assignment  
↓  
SQLite Database  
↓  
Analytics and Audit Trail

The AI component assists with interpreting barrier descriptions. The remaining workflow manages recommendations, approvals, assignments and follow-up tracking.

## 9. Project Structure

```text
PATHORA-2036/
│
├── app.py
├── database.py
├── engine.py
├── audit.py
├── requirements.txt
├── README.md
├── ARCHITECTURE.md
├── TESTING_CHECKLIST.md
├── .gitignore
├── Start_TRACE-Care_AI.bat
│
├── .streamlit/
│   └── secrets.toml        # Local API key; never upload
│
└── pages/
    ├── 1_Patient_Registration.py
    ├── 2_Patient_Records.py
    ├── 3_Barrier_Identification.py
    ├── 4_Case_Management.py
    ├── 5_Follow_Up_Tracking.py
    ├── 6_Analytics.py
    ├── 7_Care_Pathway_Monitoring.py
    └── 8_Audit_Trail.py
```

## 10. Installation and Setup

### Prerequisites

- Python 3.10 or later
- pip
- Git
- Google Gemini API key

### Step 1: Clone the repository

```bash
git clone https://github.com/mithrahamsika/PATHORA-2036.git
cd PATHORA-2036
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure the Gemini API key

Create a file named `secrets.toml` inside the `.streamlit` folder.

Add:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Keep this file private. Never commit or upload your API key.

### Step 6: Run PATHORA

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 11. Privacy and Responsible AI

PATHORA is an academic healthcare innovation prototype.

- Use synthetic demonstration data only.
- Do not upload real patient names, contact details or medical records.
- AI-generated barrier classifications may require correction.
- Recommendations are operational suggestions, not medical diagnoses or treatment instructions.
- Human approval is required before recommended actions are carried out.
- The prototype is not clinically validated, certified or deployed in a healthcare environment.

## 12. Current Scope and Future Development

**Current prototype**

- Patient registration and records
- Gemini-powered barrier identification
- Explainable operational recommendations
- Human approval and rejection
- Staff assignment and intervention tracking
- Follow-up monitoring
- Analytics dashboard
- Workflow audit trail

**Potential future enhancements**

- Multilingual patient communication
- FHIR-based healthcare interoperability
- Hospital information system integration
- Community support and resource directories
- Role-based access control
- Secure cloud deployment
- Intervention effectiveness and equity analytics
- Advanced AI-assisted care coordination

## 13. Our Vision

We believe healthcare follow-up should not stop at identifying a missed appointment.

It should help teams understand the barrier, coordinate meaningful support and monitor whether the patient successfully reconnects with care.

**Identify the barrier. Coordinate the action. Track the outcome. Close the care loop.**

**PATHORA**  
AI-Powered Healthcare Coordination  
Powered by TRACE-Care | 2026
