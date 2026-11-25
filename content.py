"""Everything the site says lives here.

Edit this file, then run `python3 build.py` to regenerate docs/index.html.
"""

NAME = "Christopher Zarges"
SHORT_NAME = "Chris Zarges"
EMAIL = "chris_zarges@icloud.com"
GITHUB = "chriszarges"
LINKEDIN = "https://www.linkedin.com/in/christopherzarges"

TAGLINE = "IT student · Ensign College · Utah"
HEADLINE = "I troubleshoot systems under pressure. Now the systems are <em>computers</em>."
LEDE = (
    "I'm Christopher Zarges, an IT student with a 4.0 GPA heading into IT support and "
    "cybersecurity. I bring years of root-cause troubleshooting, calm crisis handling, and "
    "strict confidentiality work from a secure psychiatric hospital."
)

# The help-desk ticket beside the headline: (label, value, pill style or None)
TICKET = [
    ("Request", "Full-time, entry-level IT role", None),
    ("Focus", "IT support → cybersecurity", None),
    ("Assignee", NAME, None),
    ("Priority", "High", "hi"),
    ("Status", "Open to offers", "ok"),
]

# The four numbers under the headline: (number, what it means)
FIGURES = [
    ("4.0", "GPA in IT coursework at Ensign College"),
    ("0", "privacy violations across 4 biannual security audits"),
    ("22", "patients' confidential records safeguarded daily"),
    ("3", "truck fleet kept running with root-cause repairs"),
]

STORY_TITLE = "From the field and the ward to the server room"
STORY = [
    "I grew up in a small farming community in Northern California, where you fix what breaks "
    "yourself. That habit followed me into construction, where I kept a fleet of sewer and vacuum "
    "trucks running without on-site support, and into door-to-door solar sales, where I learned "
    "to explain technical products in plain language to anyone who opened the door.",
    "Today I work as a psychiatric technician on a secure forensic unit at Utah State Hospital. "
    "The job runs on de-escalation, precise reporting, and strict security and privacy protocols. "
    "Those are the same skills a good help desk runs on.",
    "I'm studying IT full time at Ensign College while working full time, building toward a career "
    "in cybersecurity. I'm looking for a full-time IT role where I can start solving problems on "
    "day one.",
]
STORY_QUOTE = (
    "Calm under pressure, careful with sensitive information, and clear with people who aren't "
    "technical. That's the job I've been doing all along."
)

# Newest first. "current": True adds the green "Current" marker.
EXPERIENCE = [
    {
        "dates": "01/2025 – Present",
        "current": True,
        "title": "Psychiatric Technician",
        "org": "Utah State Hospital, Forensic Unit · Provo, UT",
        "points": [
            "Defuse 4+ behavioral incidents per shift on a 22-patient secure forensic unit using "
            "SIT/CPI crisis-prevention techniques.",
            "Deliver clear patient status reports to a care team of technicians, RNs, physicians, "
            "and psychologists, keeping treatment plans accurate and on schedule.",
            "Safeguard confidential records for 22 patients under strict facility security and "
            "privacy protocols, with zero violations through 4 biannual audits.",
        ],
        "it_terms": ["Incident response", "Security policy compliance",
                     "Handling sensitive data", "Escalation and status reporting"],
    },
    {
        "dates": "01/2024 – 12/2025",
        "title": "Door-to-Door Sales Representative",
        "org": "Sunrun · California",
        "points": [
            "Prospected 150–200 homes a day explaining solar technology and financing in plain "
            "language, generating 59 leads.",
            "Converted 59 leads into 41 in-home appointments by tailoring each presentation to "
            "the homeowner's questions.",
            "Closed 24 solar contracts, converting 58% of appointments.",
        ],
        "it_terms": ["Explaining tech to end users", "Customer service", "Persistence"],
    },
    {
        "dates": "01/2021 – 12/2024",
        "title": "Construction Operator, Sewer & Vacuum Truck",
        "org": "Multiple construction companies · Rocklin, CA & Pleasant Grove, UT",
        "points": [
            "Diagnosed and repaired equipment failures across a 3-truck fleet using root-cause "
            "troubleshooting, keeping jobs on schedule without on-site support.",
            "Ran daily inspections and system tests, catching issues early to reduce unplanned "
            "downtime.",
            "Documented about 200 jobs a year in detailed reports and coordinated with 6 "
            "contractors across 45 projects.",
        ],
        "it_terms": ["Root-cause analysis", "Preventive maintenance",
                     "Ticket documentation", "Vendor coordination"],
    },
    {
        "dates": "01/2017 – 12/2019",
        "title": "Full-Time Volunteer Representative",
        "org": "The Church of Jesus Christ of Latter-day Saints · Pennsylvania",
        "points": [
            "Led 6–8 missionaries at a time, coordinating community outreach and volunteer efforts.",
            "Knocked on about 150 doors a day, talking with roughly 20 people daily.",
        ],
        "it_terms": ["Team leadership", "Communication"],
    },
]

SCHOOL = "Ensign College"
EDUCATION = [
    ("Degree", "Associate of Science, Applied Learning & General Education"),
    ("Certificate", "Technical Support Engineering"),
    ("GPA", "4.0"),
    ("Expected", "2028 · Salt Lake City, UT"),
]

# (name, short note on the right)
CERTIFICATIONS = [
    ("Technical Support Engineering Certificate", "In progress"),
    ("SIT/CPI crisis prevention", "Training"),
    ("Commercial Driver's License, Class A", "CDL-A"),
    ("OSHA 10-Hour Safety", "OSHA 10"),
    ("CPR", "Certified"),
]

SKILLS = {
    "Technical": ["PC hardware & peripherals", "Troubleshooting", "Root-cause analysis",
                  "Microsoft 365", "Word · Outlook · Excel", "Python (learning)", "Git & GitHub"],
    "Security": ["Confidentiality protocols", "Security policy compliance", "Audit readiness",
                 "Incident documentation"],
    "People": ["De-escalation", "Plain-language explanations", "Team leadership",
               "Clear status reporting"],
}

# Repos always shown, with your own wording. On the live site, any other public
# repo appears automatically underneath these.
FEATURED_REPOS = [
    {
        # Links to the demo copy, which has only made-up data. Share it (Share menu,
        # anyone with the link) before the site goes live, or recruiters can't open it.
        "name": "Every Cent",
        "url": "https://claude.ai/artifact/QfMipznWRUDb5oXWZomEFz",
        "language": "Web app",
        "kind": "Personal project",
        "description": "A shared household budgeting app. It imports bank transactions from CSV "
                       "files and sorts them into categories automatically, tracks account balances "
                       "and net worth, shows recurring bills on a calendar, and follows debt payoff "
                       "on its own tab. I built it through AI-assisted development, directing the "
                       "design and testing each feature against real-world use.",
        "tags": ["AI-assisted development", "CSV import", "Personal finance"],
    },
    {
        "name": "CS104-VitalLink",
        "url": "https://github.com/chriszarges/CS104-VitalLink",
        "language": "Python",
        "kind": "Coursework",
        "description": "CS 104 project: Python basics and a structured patient record in JSON with "
                       "vitals, medications, assessment, and plan, using a fictional patient.",
    },
    {
        "name": "chriszarges.github.io",
        "url": "https://github.com/chriszarges/chriszarges.github.io",
        "language": "Python",
        "kind": "This site",
        "description": "A small static-site generator in plain Python. Content lives in a Python "
                       "file and one script builds the HTML for GitHub Pages.",
    },
]

# Repos to keep off the site (case doesn't matter).
HIDDEN_REPOS = ["Hello-world"]

CONTACT_BLURB = (
    "I'm looking for a full-time, entry-level IT support or security role. "
    "The fastest way to reach me is email or LinkedIn."
)
