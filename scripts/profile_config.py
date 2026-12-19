"""
Everything personal about the profile README lives here. The render scripts
import it, so editing this one file (and running the workflow) updates every card.
"""

GITHUB_USER = "SheerWill007"
PROMPT = "aman@github"            # shown in terminal title bars

# ---- hero card ----------------------------------------------------------------
FIRST_NAME = "Aman"
LAST_NAME = "Law"
ROLE = "AI ENGINEER · DESIGN ENGINEER · FULL-STACK"
TAGLINE = [
    "I build end-to-end products where design",
    "and engineering are a single discipline.",
]
SITE = "willx.tech"

# Portrait: the workflow downloads your GitHub avatar and turns it into ASCII.
# INVERT suits a light drawing on a black background (like your current avatar):
# bright areas become dense light characters on a dark panel.
PORTRAIT_INVERT = True

# ---- three tiles (name, label, number, word, blurb) ----------------------------
# "number" counts up when it starts with digits (22K+, 13); anything else is shown as is.
TILES = [
    ("build", "BUILD", "22K+", "orders",
     "Store and order systems for clothing brands, two years without a failure."),
    ("ship", "SHIP", "13", "live apps",
     "F1 telemetry, fraud detection and AI agent sandboxes, live on Vercel and Render."),
    ("study", "STUDY", "B.Tech", "CSE",
     "Parul University, class of 2027. Graphic intern at Netsec Infotech."),
]

# ---- featured repos (name, description, language) ------------------------------
REPOS = [
    ("Formula-I", "Boxup: real-time F1 telemetry, race analytics and ML championship predictions on Kafka.", "Python"),
    ("Pluto", "Multi-agent AI workspace: RAG over your documents, Gmail triage and code generation.", "Python"),
    ("Agent-Sandbox", "Firecracker microVMs for AI agents, ~90 ms cold starts, with an SDK and MCP server.", "TypeScript"),
    ("Fintech-Fraudies", "Real-time fraud detection: ML risk scoring and transaction monitoring in one monorepo.", "TypeScript"),
]

# ---- portfolio box (address shown, one-line blurb) -----------------------------
PORTFOLIO = ("willx.tech", "Every project, case study and write-up I've shipped, in one place.")

# ---- socials box (file key, name, handle, dot colour); links are set in README.md --
SOCIALS = [
    ("linkedin", "LinkedIn", "in/willxtech", "#0a66c2"),
    ("medium", "Medium", "@williamtecumsehsherman007", "#e6edf3"),
    ("substack", "Substack", "@sheerwill007", "#ff6719"),
    ("instagram", "Instagram", "@thatguy.william", "#e1306c"),
]
