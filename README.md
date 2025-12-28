# The Local Guide – Dhule Edition

This project is a simple prototype built for the theme **“The Local Guide”**.  
It demonstrates how an AI system can be taught local language and cultural
knowledge using a custom context file.

The prototype focuses on **Dhule city (Maharashtra, India)** and explains
local slang and food culture in a beginner-friendly way.

---

## Problem Statement

Most general-purpose AI systems lack understanding of local language,
slang, and cultural nuances, especially for smaller cities.
This often results in generic or incorrect responses.

---

## Solution

To address this, a **custom context file (`product.md`)** was created
containing Dhule-specific information such as:
- Common local slang and meanings
- Language preferences
- Street food culture
- Rules for how responses should be framed

Using this context, a lightweight Python prototype was built that behaves
like a **local guide** rather than a generic assistant.

---

## How Kiro Was Used

Kiro was used as a **context-aware development assistant**.

- `product.md` defines all local knowledge and behavioral rules
- Kiro guided the structure of the context file
- Kiro assisted in shaping the logic and responses of the prototype
- This context-first approach significantly reduced development time

The goal of the project is to demonstrate **workflow and concept**, not
a production deployment.

---

## Project Structure
- `product.md` – Local knowledge and rules
- `app.py` – Prototype logic
- `.kiro/` – Kiro configuration


---

## Tech Stack

- Python
- Context-driven design
- Kiro (development assistant)

---

## Future Improvements

- Add more cities and regions
- Improve natural language understanding
- Build a simple web interface
- Integrate real-time AI inference

---

## Author

Deepanjali Patil
