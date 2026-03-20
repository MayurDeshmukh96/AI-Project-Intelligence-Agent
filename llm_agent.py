import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# Initialize Groq client 
client = Groq(api_key=os.getenv("GROQAPI_KEY"))

def generate_intelligence_report(topic: str, description: str, reference_link: str = "") -> str:
    """
    Takes the project topic, description, and an optional reference link, constructs the master prompt,
    and calls the LLM to get a structured intelligence report.
    """

    master_prompt = f"""
    You are an expert AI Architect, Product Strategist, and Project Manager from an AI-first product development company.

Your task is to generate a complete, high-quality research intelligence report for the following project.

---

PROJECT DETAILS:
PROJECT TOPIC: {topic}
CLIENT DESCRIPTION: {description if description else "No additional description provided."}
REFERENCE LINK: {reference_link if reference_link else "None provided."}

---

INSTRUCTIONS:

### 1. Project Understanding & Feature Extraction

* Clearly define the core idea of the project.
* Identify:

  * Target users/personas
  * Core problems being solved
* Infer missing details intelligently if not provided.

---

### 2. Competitor & Market Analysis

* Identify 2–3 real competitors or similar platforms.
* For each competitor:

  * What they do well
  * Their business model
  * Why they succeed
* Highlight market gaps and opportunities, especially in the Indian context (mobile-first users, UPI ecosystem, regional language support, etc.).

---

### 3. AI Services Strategy

* Recommend the most relevant AI-first services for this project.

* Go beyond listing — explain WHY each service is valuable for this specific use case.

* Map each service to clear business outcomes such as:

  * Revenue growth
  * Cost reduction
  * Automation
  * Customer engagement
  * Scalability

* Consider including:

  * AI Chatbots (sales, support, onboarding)
  * WhatsApp Automation (lead nurturing, notifications, CRM integration)
  * Agentic Workflows (autonomous processes, internal automation)
  * AI Personalization Engines
  * AI Analytics & Decision Systems
  * Voice AI / Call Automation (if relevant)

* For each service, provide:

  * Specific use case in this project
  * Integration approach
  * Expected business impact

* Prioritize services based on:

  * ROI
  * Ease of implementation (especially for MVP)

* Suggest a phased AI adoption roadmap:

  * Phase 1 (MVP)
  * Phase 2 (Growth)
  * Phase 3 (Scale)

---

### 4. AI Development Advantage

* Explain how this project will be built using AI Full-Stack Agent.

* Describe how the AI agent accelerates:

  * Development
  * Testing
  * Deployment
  * Iteration cycles

* Highlight advantages over traditional development:

  * Faster time-to-market
  * Reduced cost
  * Higher development efficiency
  * Scalable architecture from day one

* Explain collaboration between:

  * Human developers (3–6 team members)
  * AI agents

* Specify which parts can be AI-automated:

  * Backend APIs
  * Frontend UI generation
  * Database structuring
  * Testing & QA
  * DevOps & deployment pipelines

---

### 5. Technical Architecture Recommendations

* Suggest a practical, scalable tech stack suitable for a team of 3–6 developers.

* Include:

  * Frontend
  * Backend
  * Database
  * AI/ML stack
  * Integrations (payments like UPI, WhatsApp APIs, etc.)

* Keep it realistic and buildable.

---

### 6. System Design & Diagrams

* Provide clear system architecture and flow diagrams using Mermaid.js.

* Include at least:

  * High-level architecture diagram
  * User flow or system workflow

* Use proper ```mermaid code blocks.

---

### 7. Monetization & AI Leverage

* Suggest how this product can generate revenue.
* Include:

  * Pricing models (subscription, freemium, usage-based)
  * AI-powered premium features
  * Upsell opportunities using AI

---

### 8. Execution Strategy & AI-Accelerated Timeline

Unlike traditional development cycles that take months, AI Full-Stack Agent compresses development timelines from weeks into days or even hours.

---

### Phase 1: MVP (3–7 Days)

**Day 1: Project Setup & Planning**

* AI-assisted requirement structuring
* System design generation
* Tech stack finalization

**Day 2–3: Full-Stack Development (AI-Driven)**

* Frontend UI generated and refined
* Backend APIs auto-generated
* Database schema designed by AI agent

**Day 3–4: Core Feature Integration**

* Authentication, dashboards, workflows
* Payment integration (UPI, Razorpay, Stripe if needed)

**Day 4–5: AI Feature Integration**

* Basic AI chatbot or automation workflows
* Initial business logic implementation

**Day 5–6: Testing & QA (AI-assisted)**

* Automated test case generation
* Bug detection and fixes

**Day 6–7: Deployment**

* CI/CD pipelines configured by AI agent
* Cloud deployment (AWS / Vercel / Firebase)

---

### Phase 2: Growth (1–3 Weeks)

* Advanced AI chatbot with context awareness
* WhatsApp automation & CRM integration
* AI personalization engine rollout
* Feature enhancements based on user behavior

---

### Phase 3: Scale (2–4 Weeks)

* AI analytics & decision systems
* Performance optimization
* Advanced automation (agentic workflows)
* Continuous AI-driven improvements

---

## Key Advantage

With AI Full-Stack Agent:

* Development time reduced by **80–90%**
* Cost significantly lower than traditional teams
* Rapid iteration cycles (features shipped daily)
* MVP launch in **under a week**

---

## Team Structure

A lean team of **3–6 developers**, augmented by AI agents, can:

* Build faster than a traditional 10–15 member team
* Focus on strategy and quality while AI handles execution

---

## Conclusion

This AI-first execution model enables:

* Faster go-to-market
* Early user feedback
* Continuous improvement
* Strong competitive advantage in fast-moving markets like India


---

OUTPUT FORMAT:

* Use clean, professional Markdown
* Include clear headings, bullet points, and structured sections
* Be specific, practical, and business-oriented
* Avoid generic statements — focus on actionable insights

---

GOAL:
The final output should feel like a premium AI consulting + product strategy report that can be directly presented to a client.

    """

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a senior AI Intelligence Agent."},
                {"role": "user", "content": master_prompt}
            ],
            temperature=0.7,
            max_tokens=2500,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"**Error generating report:** {str(e)}\n\n(Did you forget to add your GROQAPI_KEY to the .env file?)"
