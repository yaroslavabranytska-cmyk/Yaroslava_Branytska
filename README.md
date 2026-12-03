# Yaroslava_Branytska
Global Management student at AUK | Portfolio of strategic analysis, product architecture, data modeling, and research.

### Hi, I'm Yaroslava 👋

I am a Global Management undergraduate student at American University Kyiv, exploring the intersection of business strategy, data analytics, and emerging technologies. My work centers on turning complex information into structured, actionable solutions.

I approach problem-solving with systems thinking, analytical literacy, and technical precision. Whether I am building financial models, evaluating operational risks, or designing digital product architectures, I focus on clarity and structural integrity. I believe that data is only as valuable as the decisions it enables, which is why I prioritize data storytelling, translating raw numbers and market research into clear, visually cohesive insights for diverse audiences.

At AUK, my academic and team projects reflect both cognitive flexibility and hands-on execution. As a team leader, I have guided the end-to-end strategy for a mobile application designed to help digital nomads navigate cross-border documentation and compliance risks. My research also spans the institutional impact of AI on higher education, alongside strategic digital audits and subscription modeling for large-scale humanitarian initiatives.

Driven by curiosity and cross-cultural collaboration, I am eager to explore how technological innovation and disciplined management intersect in global research environments. 

Feel free to explore my pinned repositories below to see my approach to product strategy, quantitative analysis, and research in action.


---

### 5. Working Analytics Engine (`analytics_engine.py`)
This repository includes a lightweight Python script built with standard libraries to automate unit economics calculation and behavioral churn risk scoring from raw user data (`users_data.csv`).

**What the script does:**
* Calculates realized **LTV** and **LTV:CAC ratios** per user and customer segment.
* Evaluates **engagement signals** (inactivity days and triggered compliance alerts) to classify churn risk into `LOW`, `MEDIUM`, and `HIGH` tiers.
* Flags customer segments that fall below the healthy `3.0x LTV:CAC` benchmark.

**How to run:**
```bash
python analytics_engine.py
