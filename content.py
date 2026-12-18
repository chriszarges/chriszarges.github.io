"""Everything the site says lives here.

Edit this file, then run `python3 build.py` to regenerate docs/index.html.
"""

NAME = "Christopher Zarges"
SHORT_NAME = "Chris Zarges"
EMAIL = "chris_zarges@icloud.com"
GITHUB = "chriszarges"
LINKEDIN = "https://www.linkedin.com/in/christopherzarges"

# Your photo, beside your name at the top. Save it in docs/ under this name
# (a portrait crop works best, about 4:5). Until the file exists the page shows an empty frame.
PHOTO = "photo.jpg"
PHOTO_ALT = "Chris Zarges"

# Dec 17: the lines that read like marketing copy were rewritten in plain words.
# Change anything that doesn't sound like you.

TAGLINE = "IT student · Ensign College · Utah"
HEADLINE = "I stay calm and fix what's broken. Now I do it with <em>computers</em>."
LEDE = (
    "I'm an IT student at Ensign College with a 4.0 GPA. I've worked in a secure psychiatric "
    "hospital, kept construction trucks running, and sold solar door to door. Each job taught me "
    "to find the cause of a problem and explain it plainly. I'm looking for a full-time IT support role."
)

# The four numbers under the headline: (number, what it means)
FIGURES = [
    ("4.0", "GPA in IT coursework at Ensign College"),
    ("0", "privacy violations across 4 biannual security audits"),
    ("22", "patients' confidential records safeguarded daily"),
    ("3", "truck fleet kept running with root-cause repairs"),
]

STORY_TITLE = "How I got into IT"
STORY = [
    "I grew up in a small farming community in Northern California, where you fix what breaks "
    "yourself. That habit followed me into construction, where I kept a fleet of sewer and vacuum "
    "trucks running without on-site support, and into door-to-door solar sales, where I learned "
    "to explain technical products in plain language to anyone who opened the door.",
    "Today I work as a psychiatric technician on a secure forensic unit at Utah State Hospital. "
    "Every shift I calm people down, find out what happened, write it up clearly, and follow "
    "strict security and privacy rules. That's a lot of what a help desk does.",
    "I'm studying IT full time at Ensign College while working full time, building toward a career "
    "in cybersecurity. On the side I build home labs and small apps to practice, and I'm studying "
    "for CompTIA A+.",
]
# Leave this as "" to hide the quote.
STORY_QUOTE = (
    "I'm calm under pressure, careful with private information, and good at explaining things to "
    "people who aren't technical."
)

# Your résumé as a PDF. Save it in docs/ under this name and a "Résumé" button appears
# at the top and in Contact. Leave off your phone number and street address.
RESUME = "resume.pdf"

# Newest first. "current": True adds the "Now" marker.
# "it_terms" shows as a plain "Carries over" line under each job; delete a list to hide it.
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
    ("CompTIA A+ (Core 1 and Core 2)", "Studying"),
    ("SIT/CPI crisis prevention", "Training"),
    ("Commercial Driver's License, Class A", "CDL-A"),
    ("OSHA 10-Hour Safety", "OSHA 10"),
    ("BLS (Basic Life Support)", "Certified"),
]

SKILLS = {
    "Technical": ["Windows Server & Active Directory", "Group Policy", "DNS",
                  "AWS EC2", "PC hardware & troubleshooting", "Microsoft 365",
                  "Python", "Raspberry Pi", "Git & GitHub"],
    "Security": ["NTFS & share permissions", "Confidentiality protocols",
                 "Security policy compliance", "Audit readiness", "Incident documentation"],
    "People": ["De-escalation", "Plain-language explanations", "Team leadership",
               "Clear status reporting"],
}

# Repos always shown, with your own wording. On the live site, any other public
# repo appears automatically underneath these.
FEATURED_REPOS = [
    {
        # Hand-written page in docs/ad-domain-join/ (build.py leaves it alone).
        "name": "Joining a Client to an AD Domain on AWS",
        "url": "ad-domain-join/",
        "language": "Home lab",
        "kind": "IT 125 · Case study",
        "description": "Built a Windows Server 2022 domain controller on AWS EC2, joined a Windows "
                       "client, and pushed a domain wallpaper through Group Policy. Includes a "
                       "troubleshooting log covering DNS, Group Policy, share and NTFS permissions, "
                       "and instance sizing.",
        "tags": ["Active Directory", "DNS", "Group Policy", "AWS EC2"],
    },
    {
        # The code stays private. Screenshots live in docs/techforge/; add more there
        # (Cyber Lab, subnetting drill, tutor) with a line each under "shots".
        "name": "TechForge",
        "language": "Python · Flask",
        "kind": "Personal project · In progress",
        "description": "A practice app for IT help desk and security work. It has 65 help desk "
                       "tickets where you investigate, pick the root cause and fix, and write "
                       "ticket notes, plus 35 security scenarios that start from an alert, like a "
                       "phishing email or a suspicious sign-in. I built it with AI assistance, and "
                       "the code is private while I get it ready to launch.",
        "tags": ["Help desk", "Incident response", "AI-assisted development"],
        "shots": [
            {"src": "techforge/dashboard.webp",
             "alt": "TechForge dashboard showing level, XP, tickets resolved and progress by "
                    "skill track.",
             "caption": "Dashboard: level, XP and progress by skill track."},
            {"src": "techforge/ticket-queue.webp",
             "alt": "TechForge ticket screen: the user's description, a timed work log, "
                    "troubleshooting steps to choose from, and the tutor panel.",
             "caption": "Working a ticket: user details, a timed work log and investigation steps."},
            {"src": "techforge/ticket-result.webp",
             "alt": "TechForge result for a slow-computer ticket: 100 out of 100, root cause and "
                    "fix marked correct, with my ticket notes and the tutor's debrief.",
             "caption": "A ticket I solved: full drive found, fixed, and written up. Scored 100/100."},
        ],
    },
    {
        "name": "VitalLink Alert Button",
        "url": "https://github.com/chriszarges/CS104-VitalLink-AlertButton",
        "language": "Python · Raspberry Pi",
        "kind": "CS 104 · Hardware",
        "description": "A physical alert button wired to a Raspberry Pi. Pressing it sends a "
                       "message to a phone through the Telegram API. The bot's key is kept in a "
                       "separate file that never goes to GitHub.",
        "tags": ["Raspberry Pi", "GPIO", "Telegram API"],
    },
    {
        # Make the repo public on GitHub before you publish this, or the link won't open.
        "name": "Finance Dashboard",
        "url": "https://github.com/chriszarges/finance-dashboard-",
        "language": "TypeScript",
        "kind": "Personal project",
        "description": "Imports CSV files from any bank, sorts each transaction into a category, "
                       "skips duplicates, and shows monthly spending, budgets and recurring bills. "
                       "Uses PostgreSQL, has automated tests, and ships with made-up sample data "
                       "only. Built with AI assistance.",
        "tags": ["Next.js", "PostgreSQL", "AI-assisted development"],
    },
    {
        # Make the repo public on GitHub before you publish this, or the link won't open.
        "name": "Habit Garden",
        "url": "https://github.com/chriszarges/habit-garden",
        "language": "TypeScript",
        "kind": "Personal project",
        "description": "A habit tracker where each habit is a plant that grows with your streak. "
                       "Passwords are hashed, an account locks after 5 wrong passwords, and you "
                       "can download or delete all your data. Built with AI assistance.",
        "tags": ["Next.js", "Account security", "AI-assisted development"],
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

# Repos to keep off the automatic list (case doesn't matter). Featured repos whose
# card name differs from the repo name are listed here so they don't show twice.
HIDDEN_REPOS = ["Hello-world", "movie-night-matcher", "CS104-VitalLink-AlertButton",
                "finance-dashboard-", "habit-garden"]

CONTACT_BLURB = (
    "I'm looking for a full-time, entry-level IT support or security role. "
    "The fastest way to reach me is email or LinkedIn."
)
