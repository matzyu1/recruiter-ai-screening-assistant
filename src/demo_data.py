DEMO_JOB_SETS = {
    "Junior Accountant": {
        "industry": "Finance",
        "must_have": [
            "Accounting degree or AAT Level 3",
            "Excel",
            "Bank reconciliation",
            "Journal entries",
            "Attention to detail",
        ],
        "nice_to_have": [
            "Power BI",
            "Xero",
            "QuickBooks",
            "VAT returns",
            "Month-end reporting",
        ],
    },
    "Junior Marketing Analyst": {
        "industry": "Marketing",
        "must_have": [
            "Google Analytics",
            "Excel",
            "Campaign reporting",
            "Data visualisation",
            "Clear communication",
        ],
        "nice_to_have": [
            "Power BI",
            "SQL",
            "A/B testing",
            "SEO",
            "Social media analytics",
        ],
    },
    "Junior Operations Coordinator": {
        "industry": "Operations",
        "must_have": [
            "Process documentation",
            "Excel",
            "Stakeholder coordination",
            "Scheduling",
            "Problem solving",
        ],
        "nice_to_have": [
            "Power Automate",
            "Inventory tracking",
            "Tableau",
            "Lean process improvement",
            "Customer support operations",
        ],
    },
}


DEMO_CVS = [
    {
        "name": "Maya Patel",
        "target": "Junior Accountant",
        "tag": "Exact match",
        "text": """
Maya Patel
Junior Accountant

Accounting graduate with AAT Level 3, strong Excel skills, bank reconciliation experience,
journal entries, VAT returns, month-end reporting, Xero, QuickBooks, and Power BI dashboards.
Known for attention to detail and accurate finance documentation.
""".strip(),
    },
    {
        "name": "Oliver Chen",
        "target": "Junior Marketing Analyst",
        "tag": "Exact match",
        "text": """
Oliver Chen
Junior Marketing Analyst

Marketing analytics graduate with Google Analytics, Excel, campaign reporting, data
visualisation, clear communication, SQL, Power BI, A/B testing, SEO, and social media
analytics experience from internship projects.
""".strip(),
    },
    {
        "name": "Aisha Green",
        "target": "Junior Operations Coordinator",
        "tag": "Exact match",
        "text": """
Aisha Green
Junior Operations Coordinator

Operations assistant with process documentation, Excel trackers, stakeholder coordination,
scheduling, problem solving, inventory tracking, Power Automate, Tableau, lean process
improvement, and customer support operations experience.
""".strip(),
    },
    {
        "name": "Sam Rivera",
        "target": "Cross-industry",
        "tag": "Transferable",
        "text": """
Sam Rivera
Community Projects Coordinator

Led a volunteer food-bank scheduling project for 40 volunteers, built no-code dashboards,
automated weekly status updates, documented processes, solved logistics issues, coordinated
stakeholders, and delivered an excellent final project using Power Automate, Excel, and Tableau.
Does not have a formal accounting licence or Google Analytics experience.
""".strip(),
    },
    {
        "name": "Ben Walker",
        "target": "Junior Accountant",
        "tag": "Near match",
        "text": """
Ben Walker
Finance Assistant

Experience with Excel, invoice checking, bank reconciliation, QuickBooks, VAT return support,
and careful record keeping. Some exposure to journal entries, but no AAT qualification listed.
""".strip(),
    },
    {
        "name": "Nina Brooks",
        "target": "Junior Marketing Analyst",
        "tag": "Near match",
        "text": """
Nina Brooks
Marketing Assistant

Created campaign reporting packs, used Excel and Google Analytics, wrote clear stakeholder
updates, supported SEO checks, and reviewed social media analytics. Limited SQL experience.
""".strip(),
    },
    {
        "name": "Leo Martin",
        "target": "Junior Operations Coordinator",
        "tag": "Near match",
        "text": """
Leo Martin
Customer Operations Assistant

Managed scheduling, customer support operations, stakeholder coordination, problem solving,
Excel trackers, and process documentation for a student support desk. No Power Automate listed.
""".strip(),
    },
    {
        "name": "Priya Shah",
        "target": "Junior Accountant",
        "tag": "Partial match",
        "text": """
Priya Shah
Data Assistant

Strong Excel, Power BI, data visualisation, SQL, and reporting experience. Supported budget
tracking but has no accounting degree, AAT licence, bank reconciliation, or journal entries.
""".strip(),
    },
    {
        "name": "Tom Evans",
        "target": "Junior Marketing Analyst",
        "tag": "Partial match",
        "text": """
Tom Evans
Content Coordinator

Clear communication, SEO, social media analytics, campaign reporting, and A/B testing exposure.
Basic Excel. No Google Analytics or SQL evidence found.
""".strip(),
    },
    {
        "name": "Hannah Lewis",
        "target": "Junior Operations Coordinator",
        "tag": "Partial match",
        "text": """
Hannah Lewis
Admin Assistant

Scheduling, stakeholder coordination, customer support, and careful documentation. Limited Excel
and no clear process improvement, automation, inventory tracking, or dashboard evidence.
""".strip(),
    },
]


SCORING_GUIDE = {
    "normal": [
        "Must-have requirements carry most of the score.",
        "Missing several must-haves creates a cap, even if nice-to-have skills are strong.",
        "Nice-to-have evidence improves the score but rarely rescues a poor must-have fit.",
        "Use this mode for conventional screening and compliance-heavy roles.",
    ],
    "darkhorse": [
        "Must-haves still matter, but the cap is loosened.",
        "Exceptional projects, volunteering, automation, leadership, or transferable evidence can lift the score.",
        "Extra nice-to-have skills receive more weight.",
        "Use this mode when the recruiter wants to spot unconventional high-potential candidates.",
    ],
}
