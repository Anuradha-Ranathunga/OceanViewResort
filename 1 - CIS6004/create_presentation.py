"""
CIS6004 - Professional & Ethical Issues in IT
Presentation: AI-Powered Surveillance Systems - Ethical, Legal, and Professional Concerns
Generates a professional PowerPoint presentation
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

# ============================================================
# COLOR SCHEME & CONSTANTS
# ============================================================
DARK_BLUE = RGBColor(0x00, 0x2B, 0x5C)       # Cardiff Met dark blue
MED_BLUE = RGBColor(0x00, 0x4B, 0x87)         # Medium blue
LIGHT_BLUE = RGBColor(0x00, 0x7B, 0xC0)       # Accent blue
ACCENT_ORANGE = RGBColor(0xE8, 0x6C, 0x00)    # Accent orange
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BLACK = RGBColor(0x00, 0x00, 0x00)
DARK_GRAY = RGBColor(0x33, 0x33, 0x33)
MED_GRAY = RGBColor(0x66, 0x66, 0x66)
LIGHT_GRAY = RGBColor(0xF2, 0xF2, 0xF2)
RED_ACCENT = RGBColor(0xC0, 0x39, 0x2B)
GREEN_ACCENT = RGBColor(0x27, 0xAE, 0x60)

SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)

prs = Presentation()
prs.slide_width = SLIDE_WIDTH
prs.slide_height = SLIDE_HEIGHT


# ============================================================
# HELPER FUNCTIONS
# ============================================================
def add_background(slide, color):
    """Set slide background color."""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_shape(slide, left, top, width, height, color, shape_type=MSO_SHAPE.RECTANGLE):
    """Add a colored shape to the slide."""
    shape = slide.shapes.add_shape(shape_type, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape


def add_textbox(slide, left, top, width, height, text, font_size=18,
                color=DARK_GRAY, bold=False, alignment=PP_ALIGN.LEFT,
                font_name='Calibri'):
    """Add a text box with formatted text."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    return txBox


def add_bullet_points(slide, left, top, width, height, items, font_size=16,
                      color=DARK_GRAY, bold_first=False, spacing=Pt(8)):
    """Add bullet points to a text box."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True

    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()

        # Handle bold prefix (text before ':')
        if bold_first and ':' in item:
            parts = item.split(':', 1)
            run1 = p.add_run()
            run1.text = parts[0] + ':'
            run1.font.bold = True
            run1.font.size = Pt(font_size)
            run1.font.color.rgb = color
            run1.font.name = 'Calibri'
            run2 = p.add_run()
            run2.text = parts[1]
            run2.font.bold = False
            run2.font.size = Pt(font_size)
            run2.font.color.rgb = color
            run2.font.name = 'Calibri'
        else:
            p.text = item
            p.font.size = Pt(font_size)
            p.font.color.rgb = color
            p.font.name = 'Calibri'

        p.space_after = spacing
        p.level = 0

    return txBox


def add_speaker_notes(slide, notes_text):
    """Add speaker notes to a slide."""
    notes_slide = slide.notes_slide
    notes_slide.notes_text_frame.text = notes_text


def add_bottom_bar(slide, slide_num, total=22):
    """Add a bottom navigation bar with slide number."""
    # Bottom bar
    add_shape(slide, Inches(0), Inches(7.0), SLIDE_WIDTH, Inches(0.5), DARK_BLUE)
    # Module info
    add_textbox(slide, Inches(0.5), Inches(7.05), Inches(8), Inches(0.4),
                "CIS6004 | Professional & Ethical Issues in IT | AI-Powered Surveillance Systems",
                font_size=10, color=WHITE)
    # Slide number
    add_textbox(slide, Inches(11.5), Inches(7.05), Inches(1.5), Inches(0.4),
                f"{slide_num} / {total}", font_size=10, color=WHITE, alignment=PP_ALIGN.RIGHT)


def add_section_header(slide, section_title, section_subtitle=""):
    """Add a section divider slide."""
    add_background(slide, DARK_BLUE)
    # Decorative line
    add_shape(slide, Inches(1.5), Inches(3.2), Inches(2), Inches(0.06), ACCENT_ORANGE)
    # Title
    add_textbox(slide, Inches(1.5), Inches(3.4), Inches(10), Inches(1.2),
                section_title, font_size=40, color=WHITE, bold=True)
    if section_subtitle:
        add_textbox(slide, Inches(1.5), Inches(4.6), Inches(10), Inches(0.8),
                    section_subtitle, font_size=20, color=RGBColor(0xBB, 0xCC, 0xDD))


# ============================================================
# SLIDE 1: TITLE SLIDE
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
add_background(slide, DARK_BLUE)

# Decorative accent bar at top
add_shape(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(0.15), ACCENT_ORANGE)

# Main title
add_textbox(slide, Inches(1.5), Inches(1.8), Inches(10.5), Inches(1.5),
            "AI-Powered Surveillance Systems",
            font_size=44, color=WHITE, bold=True)

# Subtitle
add_textbox(slide, Inches(1.5), Inches(3.3), Inches(10.5), Inches(1.0),
            "Ethical, Legal, Professional, and Social Concerns",
            font_size=26, color=RGBColor(0xBB, 0xCC, 0xDD))

# Decorative line
add_shape(slide, Inches(1.5), Inches(4.5), Inches(3), Inches(0.06), ACCENT_ORANGE)

# Module info
add_textbox(slide, Inches(1.5), Inches(5.0), Inches(10), Inches(0.5),
            "CIS6004 - Professional & Ethical Issues in IT",
            font_size=18, color=WHITE)
add_textbox(slide, Inches(1.5), Inches(5.5), Inches(10), Inches(0.5),
            "Cardiff Metropolitan University | Academic Year 2025/2026",
            font_size=14, color=RGBColor(0x99, 0xAA, 0xBB))

add_speaker_notes(slide, """Welcome to this presentation on AI-Powered Surveillance Systems.
Today I will critically examine the ethical, legal, professional, and social concerns surrounding
the deployment of artificial intelligence in surveillance technologies such as facial recognition,
predictive policing, and automated monitoring systems. I will discuss real-world case studies,
relevant legislation, professional codes of conduct, and provide evidence-based recommendations
for responsible deployment.""")


# ============================================================
# SLIDE 2: AGENDA / TABLE OF CONTENTS
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, WHITE)

# Title bar
add_shape(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2), DARK_BLUE)
add_textbox(slide, Inches(0.8), Inches(0.25), Inches(10), Inches(0.8),
            "Presentation Agenda", font_size=32, color=WHITE, bold=True)

# Agenda items with timing
agenda_items = [
    ("01", "Introduction & Topic Justification", "1 min"),
    ("02", "Ethical Concerns & Case Studies", "4 mins"),
    ("03", "Legal Framework & Compliance", "3 mins"),
    ("04", "Social Impact & Implications", "3 mins"),
    ("05", "Professional Responsibilities", "3 mins"),
    ("06", "Recommendations for Responsible AI Surveillance", "4 mins"),
    ("07", "Ethical Approach & Professional Development", "3 mins"),
    ("08", "Conclusion & Key Takeaways", "1 min"),
]

y_start = Inches(1.8)
for i, (num, title, time) in enumerate(agenda_items):
    y = y_start + Inches(i * 0.65)
    # Number circle
    shape = add_shape(slide, Inches(1.0), y, Inches(0.5), Inches(0.5),
                      MED_BLUE if i % 2 == 0 else LIGHT_BLUE, MSO_SHAPE.OVAL)
    shape.text_frame.paragraphs[0].text = num
    shape.text_frame.paragraphs[0].font.size = Pt(14)
    shape.text_frame.paragraphs[0].font.color.rgb = WHITE
    shape.text_frame.paragraphs[0].font.bold = True
    shape.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # Title
    add_textbox(slide, Inches(1.8), y + Inches(0.05), Inches(7.5), Inches(0.45),
                title, font_size=18, color=DARK_GRAY, bold=True)
    # Time
    add_textbox(slide, Inches(10.5), y + Inches(0.05), Inches(2), Inches(0.45),
                time, font_size=14, color=MED_GRAY, alignment=PP_ALIGN.RIGHT)

add_bottom_bar(slide, 2)
add_speaker_notes(slide, """Here is our agenda for today. I'll begin with an introduction and justification
for why AI-powered surveillance is a critical topic, then move through ethical, legal, social, and
professional concerns with real-world examples. I'll present evidence-based recommendations and
discuss how ethical practices support professional development. The total presentation is 20 minutes
followed by 5 minutes of Q&A.""")


# ============================================================
# SLIDE 3: INTRODUCTION - WHAT ARE AI SURVEILLANCE SYSTEMS?
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, WHITE)

add_shape(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2), DARK_BLUE)
add_textbox(slide, Inches(0.8), Inches(0.25), Inches(10), Inches(0.8),
            "Introduction: AI-Powered Surveillance Systems", font_size=30, color=WHITE, bold=True)

# Definition box
add_shape(slide, Inches(0.8), Inches(1.6), Inches(11.7), Inches(1.4), LIGHT_GRAY)
add_textbox(slide, Inches(1.0), Inches(1.7), Inches(11.3), Inches(1.2),
            "AI-powered surveillance systems integrate artificial intelligence technologies — including "
            "facial recognition, behaviour analysis, and predictive algorithms — with traditional monitoring "
            "infrastructure to enable automated identification, tracking, and profiling of individuals in "
            "public and private spaces (Zuboff, 2019).",
            font_size=16, color=DARK_GRAY)

# Key technologies
add_textbox(slide, Inches(0.8), Inches(3.3), Inches(5), Inches(0.5),
            "Key Technologies:", font_size=20, color=DARK_BLUE, bold=True)

tech_items = [
    "Facial Recognition Technology (FRT): Identifies individuals from video/image data using biometric mapping (Buolamwini and Gebru, 2018)",
    "Predictive Policing Algorithms: Uses historical data to forecast criminal activity and deploy resources (Ferguson, 2017)",
    "Automated Number Plate Recognition (ANPR): Tracks vehicle movements across networks of cameras",
    "Behavioural Analytics: AI systems that detect 'suspicious' behaviours from CCTV footage in real-time"
]
add_bullet_points(slide, Inches(0.8), Inches(3.9), Inches(11.5), Inches(3.0),
                  tech_items, font_size=15, bold_first=True)

add_bottom_bar(slide, 3)
add_speaker_notes(slide, """AI-powered surveillance systems represent the convergence of artificial
intelligence with traditional monitoring technologies. As Zuboff (2019) describes in 'The Age of
Surveillance Capitalism', these systems go beyond passive recording to actively identify, track, and
profile individuals. Key technologies include facial recognition, which uses biometric mapping to
identify people; predictive policing algorithms that forecast criminal activity; ANPR for vehicle
tracking; and behavioural analytics that flag suspicious behaviour automatically. The global AI
surveillance market was valued at approximately $21 billion in 2023 and is projected to reach $68
billion by 2030, highlighting the rapid expansion of these technologies.""")


# ============================================================
# SLIDE 4: TOPIC JUSTIFICATION
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, WHITE)

add_shape(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2), DARK_BLUE)
add_textbox(slide, Inches(0.8), Inches(0.25), Inches(10), Inches(0.8),
            "Why This Topic Matters", font_size=32, color=WHITE, bold=True)

# Statistics boxes - row 1
stats = [
    ("75+", "Countries using AI\nsurveillance (Carnegie\nEndowment, 2024)", MED_BLUE),
    ("$68B", "Projected global\nmarket value by 2030\n(MarketsandMarkets, 2024)", LIGHT_BLUE),
    ("98%", "Misidentification rate\nfor dark-skinned women\n(Buolamwini & Gebru, 2018)", RED_ACCENT),
    ("5.2M", "CCTV cameras in the\nUK alone (BSIA, 2023)", ACCENT_ORANGE),
]

for i, (stat, desc, color) in enumerate(stats):
    x = Inches(0.8) + Inches(i * 3.1)
    box = add_shape(slide, x, Inches(1.6), Inches(2.8), Inches(2.4), color)
    add_textbox(slide, x + Inches(0.2), Inches(1.7), Inches(2.4), Inches(0.8),
                stat, font_size=36, color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)
    add_textbox(slide, x + Inches(0.15), Inches(2.5), Inches(2.5), Inches(1.4),
                desc, font_size=12, color=WHITE, alignment=PP_ALIGN.CENTER)

# Justification text
add_textbox(slide, Inches(0.8), Inches(4.4), Inches(11.5), Inches(0.5),
            "Relevance to IT Professionals:", font_size=20, color=DARK_BLUE, bold=True)

justification = [
    "AI surveillance sits at the intersection of technology, human rights, law, and professional ethics",
    "IT professionals are directly responsible for designing, deploying, and maintaining these systems",
    "Growing public concern and regulatory scrutiny demand informed ethical decision-making",
    "The EU AI Act (2024) classifies real-time biometric identification as 'high-risk AI', requiring compliance"
]
add_bullet_points(slide, Inches(0.8), Inches(5.0), Inches(11.5), Inches(2.0),
                  justification, font_size=15)

add_bottom_bar(slide, 4)
add_speaker_notes(slide, """This topic is critically important for several reasons. Over 75 countries now
deploy AI surveillance technologies. The market is growing rapidly to an estimated $68 billion by 2030.
Crucially, research by Buolamwini and Gebru at MIT found that facial recognition systems had error
rates of up to 98% for dark-skinned women, raising serious equity concerns. The UK has one of the
highest concentrations of CCTV cameras globally with 5.2 million. For IT professionals, this is directly
relevant as we design and maintain these systems, and the EU AI Act now classifies real-time
biometric identification as high-risk, demanding rigorous compliance.""")


# ============================================================
# SLIDE 5: SECTION DIVIDER - ETHICAL CONCERNS
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_section_header(slide, "Section 1: Ethical Concerns",
                   "Privacy, Bias, Consent, and Proportionality")
add_bottom_bar(slide, 5)


# ============================================================
# SLIDE 6: ETHICAL CONCERNS - PRIVACY & CONSENT
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, WHITE)

add_shape(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2), DARK_BLUE)
add_textbox(slide, Inches(0.8), Inches(0.25), Inches(10), Inches(0.8),
            "Ethical Concerns: Privacy & Informed Consent", font_size=28, color=WHITE, bold=True)

# Left column - Privacy
add_shape(slide, Inches(0.8), Inches(1.5), Inches(5.6), Inches(0.06), ACCENT_ORANGE)
add_textbox(slide, Inches(0.8), Inches(1.7), Inches(5.6), Inches(0.5),
            "Erosion of Privacy Rights", font_size=20, color=DARK_BLUE, bold=True)

privacy_items = [
    "Mass surveillance captures data of innocent citizens without individual suspicion (Lyon, 2018)",
    "Facial recognition enables identification without knowledge or consent, violating autonomy",
    "Biometric data is uniquely sensitive — unlike passwords, faces cannot be changed if compromised",
    "The 'panopticon effect': awareness of surveillance alters behaviour, chilling free expression (Foucault, 1977)",
    "Utilitarian vs. Deontological tension: public safety benefits weighed against individual rights violations"
]
add_bullet_points(slide, Inches(0.8), Inches(2.3), Inches(5.6), Inches(3.0),
                  privacy_items, font_size=14)

# Right column - Consent
add_shape(slide, Inches(7.0), Inches(1.5), Inches(5.6), Inches(0.06), ACCENT_ORANGE)
add_textbox(slide, Inches(7.0), Inches(1.7), Inches(5.6), Inches(0.5),
            "Absence of Informed Consent", font_size=20, color=DARK_BLUE, bold=True)

consent_items = [
    "Citizens are rarely informed when entering facial recognition zones (Big Brother Watch, 2022)",
    "No meaningful opt-out mechanism exists in public spaces",
    "Violates the ethical principle of autonomy — individuals cannot make informed choices about their data",
    "Power asymmetry: state/corporate surveillance vs. individual agency",
    "Conflicts with Kantian ethics: individuals are treated as means (data subjects) rather than ends in themselves"
]
add_bullet_points(slide, Inches(7.0), Inches(2.3), Inches(5.6), Inches(3.0),
                  consent_items, font_size=14)

# Case study box at bottom
add_shape(slide, Inches(0.8), Inches(5.4), Inches(11.7), Inches(1.4), LIGHT_GRAY)
add_textbox(slide, Inches(1.0), Inches(5.45), Inches(3), Inches(0.4),
            "Case Study: Clearview AI", font_size=16, color=RED_ACCENT, bold=True)
add_textbox(slide, Inches(1.0), Inches(5.9), Inches(11.3), Inches(0.8),
            "Clearview AI scraped over 30 billion facial images from social media platforms without consent, "
            "creating a facial recognition database used by law enforcement agencies globally. In 2022, the UK "
            "Information Commissioner's Office (ICO) fined Clearview AI £7.5 million for unlawful data processing "
            "and ordered the deletion of UK residents' data (ICO, 2022). This case exemplifies the fundamental "
            "tension between technological capability and ethical responsibility.",
            font_size=13, color=DARK_GRAY)

add_bottom_bar(slide, 6)
add_speaker_notes(slide, """The ethical concerns surrounding AI surveillance are profound. First,
regarding privacy: mass surveillance captures data from all citizens, not just suspects. Lyon (2018)
describes this as 'surveillance culture' where monitoring becomes normalised. Biometric data like
facial features is uniquely sensitive — unlike a password, you cannot change your face. Foucault's
panopticon concept applies here: when people know they're watched, they self-censor, chilling free
expression. There's a fundamental ethical tension between utilitarian arguments for public safety and
deontological respect for individual rights.

On consent, Big Brother Watch found that citizens are rarely informed when entering facial recognition
zones, with no meaningful opt-out. This violates the principle of autonomy. Kantian ethics would argue
that treating individuals merely as data points instrumentalises them.

The Clearview AI case is particularly striking — scraping 30 billion images without consent, leading to
a £7.5 million ICO fine in 2022.""")


# ============================================================
# SLIDE 7: ETHICAL CONCERNS - ALGORITHMIC BIAS
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, WHITE)

add_shape(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2), DARK_BLUE)
add_textbox(slide, Inches(0.8), Inches(0.25), Inches(10), Inches(0.8),
            "Ethical Concerns: Algorithmic Bias & Discrimination", font_size=28, color=WHITE, bold=True)

# MIT Gender Shades Study
add_shape(slide, Inches(0.8), Inches(1.5), Inches(5.6), Inches(0.06), RED_ACCENT)
add_textbox(slide, Inches(0.8), Inches(1.7), Inches(5.6), Inches(0.5),
            "The Gender Shades Study (Buolamwini & Gebru, 2018)", font_size=18, color=DARK_BLUE, bold=True)

# Error rate comparison boxes
rates = [
    ("Light-skinned Males", "0.8%", GREEN_ACCENT),
    ("Light-skinned Females", "7.0%", RGBColor(0xF3, 0x9C, 0x12)),
    ("Dark-skinned Males", "12.0%", ACCENT_ORANGE),
    ("Dark-skinned Females", "34.7%", RED_ACCENT),
]
for i, (label, rate, color) in enumerate(rates):
    y = Inches(2.3) + Inches(i * 0.7)
    # Bar proportional to error rate
    bar_width = float(rate.strip('%')) / 34.7 * 4.5
    add_shape(slide, Inches(0.8), y, Inches(bar_width), Inches(0.5), color)
    add_textbox(slide, Inches(0.9), y + Inches(0.05), Inches(3), Inches(0.4),
                f"{label}: {rate} error", font_size=13, color=WHITE, bold=True)

add_textbox(slide, Inches(0.8), Inches(5.2), Inches(5.6), Inches(0.4),
            "Source: Buolamwini, J. and Gebru, T. (2018)", font_size=11, color=MED_GRAY)

# Right column - Broader implications
add_shape(slide, Inches(7.0), Inches(1.5), Inches(5.6), Inches(0.06), RED_ACCENT)
add_textbox(slide, Inches(7.0), Inches(1.7), Inches(5.6), Inches(0.5),
            "Broader Implications of Bias", font_size=18, color=DARK_BLUE, bold=True)

bias_items = [
    "Training Data Bias: Systems trained predominantly on lighter-skinned faces perpetuate existing inequalities (Crawford, 2021)",
    "Wrongful Arrests: Robert Williams (Detroit, 2020) was wrongfully arrested based on a false facial recognition match — the first known case in the US (ACLU, 2020)",
    "Disproportionate Impact: Minority communities face higher rates of misidentification, reinforcing systemic discrimination",
    "Feedback Loops: Predictive policing algorithms can create self-fulfilling prophecies by over-policing historically targeted communities (Ferguson, 2017)",
    "Ethical Principle Violated: Justice and fairness — AI systems should not discriminate based on protected characteristics (IEEE, 2019)"
]
add_bullet_points(slide, Inches(7.0), Inches(2.3), Inches(5.6), Inches(3.5),
                  bias_items, font_size=13, bold_first=True)

# Quote box
add_shape(slide, Inches(7.0), Inches(5.7), Inches(5.6), Inches(1.0), LIGHT_GRAY)
add_textbox(slide, Inches(7.2), Inches(5.8), Inches(5.2), Inches(0.8),
            '"If the training data reflects historical biases, the AI system will '
            'automate and scale those biases." — Kate Crawford, Atlas of AI (2021)',
            font_size=13, color=DARK_GRAY)

add_bottom_bar(slide, 7)
add_speaker_notes(slide, """Algorithmic bias in surveillance systems is one of the most pressing ethical
concerns. The landmark Gender Shades study by Buolamwini and Gebru at MIT found that commercial
facial recognition systems had dramatically different error rates across demographics — 0.8% for
light-skinned males but 34.7% for dark-skinned females. This is not just an academic finding — in
2020, Robert Williams in Detroit became the first known person in the US wrongfully arrested due to
a false facial recognition match. He was detained for 30 hours for a crime he did not commit.

Crawford (2021) explains this as a consequence of training data bias — when systems learn from
datasets that overrepresent certain demographics, they perpetuate those inequalities at scale.
Ferguson's work on predictive policing shows how algorithms create feedback loops, directing more
police to already over-policed communities, creating self-fulfilling prophecies.

This fundamentally violates the ethical principle of justice and fairness. The IEEE's Ethically Aligned
Design framework specifically states that AI systems must not discriminate based on protected
characteristics.""")


# ============================================================
# SLIDE 8: SECTION DIVIDER - LEGAL CONCERNS
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_section_header(slide, "Section 2: Legal Concerns",
                   "Legislation, Regulation, and Compliance")
add_bottom_bar(slide, 8)


# ============================================================
# SLIDE 9: LEGAL FRAMEWORK
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, WHITE)

add_shape(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2), DARK_BLUE)
add_textbox(slide, Inches(0.8), Inches(0.25), Inches(10), Inches(0.8),
            "Legal Framework: Key Legislation", font_size=28, color=WHITE, bold=True)

# Four legislation boxes
laws = [
    ("General Data Protection\nRegulation (GDPR, 2018)",
     "• Biometric data classified as 'special category' under Article 9\n"
     "• Requires explicit consent for processing\n"
     "• Data minimisation principle (Article 5)\n"
     "• Right to explanation for automated decisions (Article 22)\n"
     "• Violations: fines up to €20M or 4% of global turnover",
     MED_BLUE),
    ("UK Data Protection\nAct 2018",
     "• UK's implementation of GDPR principles\n"
     "• Governs lawful basis for data processing\n"
     "• ICO as the supervisory authority\n"
     "• Specific provisions for law enforcement processing\n"
     "• Bridges v South Wales Police tested its limits",
     LIGHT_BLUE),
    ("EU Artificial Intelligence\nAct (2024)",
     "• First comprehensive AI regulation globally\n"
     "• Real-time biometric identification classified as 'high-risk'\n"
     "• Bans social scoring systems in the EU\n"
     "• Requires transparency and human oversight\n"
     "• Mandatory impact assessments for high-risk AI",
     RGBColor(0x2C, 0x3E, 0x50)),
    ("Human Rights Act 1998\n(Article 8 ECHR)",
     "• Right to respect for private and family life\n"
     "• Surveillance must be 'necessary in a democratic society'\n"
     "• Proportionality test applies\n"
     "• Public authorities must demonstrate legitimate aim\n"
     "• Directly tested in R (Bridges) v South Wales Police [2020]",
     RGBColor(0x7F, 0x8C, 0x8D)),
]

for i, (title, content, color) in enumerate(laws):
    x = Inches(0.5) + Inches(i * 3.15)
    # Header
    header = add_shape(slide, x, Inches(1.5), Inches(2.95), Inches(1.0), color)
    header.text_frame.word_wrap = True
    header.text_frame.paragraphs[0].text = title
    header.text_frame.paragraphs[0].font.size = Pt(13)
    header.text_frame.paragraphs[0].font.color.rgb = WHITE
    header.text_frame.paragraphs[0].font.bold = True
    header.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    # Content
    add_shape(slide, x, Inches(2.5), Inches(2.95), Inches(3.6), LIGHT_GRAY)
    add_textbox(slide, x + Inches(0.1), Inches(2.6), Inches(2.75), Inches(3.4),
                content, font_size=11, color=DARK_GRAY)

add_bottom_bar(slide, 9)
add_speaker_notes(slide, """The legal landscape for AI surveillance is complex and rapidly evolving.
The GDPR classifies biometric data as 'special category' data requiring explicit consent under Article 9.
Article 22 gives individuals the right not to be subject to purely automated decision-making.

The UK Data Protection Act 2018 mirrors GDPR principles, with the ICO serving as the supervisory
authority. It was directly tested in the landmark Bridges v South Wales Police case, which I'll discuss
on the next slide.

The EU AI Act, passed in 2024, is the world's first comprehensive AI regulation. It classifies real-time
biometric identification as 'high-risk' and bans social scoring systems entirely. It mandates transparency
and human oversight for high-risk AI applications.

Finally, Article 8 of the European Convention on Human Rights, enshrined in the UK's Human Rights
Act 1998, protects the right to private life. Any surveillance must be proportionate and necessary in
a democratic society.""")


# ============================================================
# SLIDE 10: LEGAL CASE STUDY - BRIDGES
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, WHITE)

add_shape(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2), DARK_BLUE)
add_textbox(slide, Inches(0.8), Inches(0.25), Inches(10), Inches(0.8),
            "Legal Case Study: R (Bridges) v South Wales Police [2020]", font_size=26, color=WHITE, bold=True)

# Case overview
add_shape(slide, Inches(0.8), Inches(1.5), Inches(11.7), Inches(1.5), LIGHT_GRAY)
add_textbox(slide, Inches(1.0), Inches(1.55), Inches(3), Inches(0.4),
            "Case Overview", font_size=18, color=DARK_BLUE, bold=True)
add_textbox(slide, Inches(1.0), Inches(2.0), Inches(11.3), Inches(0.9),
            "Ed Bridges challenged South Wales Police's use of automated facial recognition (AFR) "
            "technology in public spaces. The Court of Appeal ruled in 2020 that the police use of AFR "
            "was unlawful, finding violations of privacy rights under Article 8 ECHR, data protection law, "
            "and the public sector equality duty (Bridges v South Wales Police [2020] EWCA Civ 1058).",
            font_size=14, color=DARK_GRAY)

# Key findings - two columns
add_textbox(slide, Inches(0.8), Inches(3.3), Inches(5.6), Inches(0.4),
            "Court of Appeal Key Findings:", font_size=18, color=DARK_BLUE, bold=True)

findings = [
    "Insufficient Legal Framework: No clear legal rules governing who could be on a watchlist or where AFR could be deployed",
    "Proportionality Failure: Police did not adequately assess whether the use of AFR was proportionate to the aim pursued",
    "Equality Impact: Police failed to take reasonable steps to investigate whether AFR had a racial or gender bias",
    "Data Protection Breach: Processing of biometric data lacked adequate safeguards required by data protection legislation"
]
add_bullet_points(slide, Inches(0.8), Inches(3.8), Inches(5.6), Inches(2.5),
                  findings, font_size=13, bold_first=True)

# Significance box
add_shape(slide, Inches(7.0), Inches(3.3), Inches(5.5), Inches(3.4), MED_BLUE)
add_textbox(slide, Inches(7.2), Inches(3.4), Inches(5.1), Inches(0.4),
            "Significance for IT Professionals", font_size=18, color=WHITE, bold=True)

significance = [
    "Established that facial recognition engages Article 8 rights and requires robust legal basis",
    "Demonstrated that technology deployment without adequate legal framework is unlawful",
    "Highlighted the requirement for algorithmic impact assessments before deployment",
    "Set precedent that public sector equality duty applies to AI systems",
    "Reinforced that IT professionals must consider legal compliance at the design stage, not as an afterthought"
]
add_bullet_points(slide, Inches(7.2), Inches(3.9), Inches(5.0), Inches(2.7),
                  significance, font_size=12, color=WHITE)

add_bottom_bar(slide, 10)
add_speaker_notes(slide, """The Bridges case is the most significant UK legal ruling on facial recognition
to date. Ed Bridges, a civil liberties campaigner, challenged South Wales Police after his face was
scanned by their AFR system while shopping and attending a peaceful protest. The Court of Appeal
ruled the use unlawful on three grounds: insufficient legal framework — there were no clear rules on
who could be on a watchlist; proportionality failure — the police hadn't adequately assessed whether
AFR was proportionate; and equality failure — they hadn't investigated potential racial or gender bias.

For IT professionals, this case establishes critical precedents: technology must have a robust legal
basis before deployment; impact assessments are mandatory, not optional; and legal compliance must
be embedded at the design stage. This connects directly to the concept of 'privacy by design' under
GDPR Article 25.""")


# ============================================================
# SLIDE 11: SECTION DIVIDER - SOCIAL CONCERNS
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_section_header(slide, "Section 3: Social Concerns",
                   "Impact on Society, Communities, and Civil Liberties")
add_bottom_bar(slide, 11)


# ============================================================
# SLIDE 12: SOCIAL CONCERNS
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, WHITE)

add_shape(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2), DARK_BLUE)
add_textbox(slide, Inches(0.8), Inches(0.25), Inches(10), Inches(0.8),
            "Social Concerns: Impact on Society", font_size=28, color=WHITE, bold=True)

# Four concern areas in grid
concerns = [
    ("Chilling Effect on Civil Liberties",
     "• Awareness of surveillance inhibits free expression, protest, and assembly "
     "(Penney, 2016)\n"
     "• Wikipedia study showed 30% decline in traffic to privacy-sensitive articles "
     "post-Snowden revelations\n"
     "• Disproportionate impact on activists, journalists, and political dissenters\n"
     "• Undermines democratic participation and freedom of thought",
     RED_ACCENT),
    ("Erosion of Public Trust",
     "• Public trust in institutions decreases when surveillance is perceived as "
     "excessive or opaque (Surveillance Camera Commissioner, 2023)\n"
     "• 'Function creep': systems deployed for one purpose expand to others "
     "without public consultation\n"
     "• Lack of transparency in how data is stored, shared, and deleted\n"
     "• Community policing relationships damaged",
     ACCENT_ORANGE),
    ("Social Inequality & Discrimination",
     "• Surveillance infrastructure disproportionately deployed in minority and "
     "low-income areas (Browne, 2015)\n"
     "• 'Digital redlining': algorithmic systems reinforce geographic and racial "
     "inequalities\n"
     "• Predictive policing perpetuates cycles of over-policing\n"
     "• Marginalised communities bear the highest costs of surveillance errors",
     MED_BLUE),
    ("Normalisation of Surveillance",
     "• Gradual acceptance of monitoring erodes privacy expectations across society "
     "(Lyon, 2018)\n"
     "• China's Social Credit System illustrates the endpoint of unchecked "
     "surveillance expansion\n"
     "• 'Nothing to hide' fallacy ignores the intrinsic value of privacy\n"
     "• Risk of authoritarian drift in democratic societies",
     RGBColor(0x2C, 0x3E, 0x50)),
]

for i, (title, content, color) in enumerate(concerns):
    col = i % 2
    row = i // 2
    x = Inches(0.5) + Inches(col * 6.3)
    y = Inches(1.5) + Inches(row * 2.8)

    # Title bar
    add_shape(slide, x, y, Inches(6.0), Inches(0.5), color)
    add_textbox(slide, x + Inches(0.2), y + Inches(0.05), Inches(5.6), Inches(0.4),
                title, font_size=15, color=WHITE, bold=True)
    # Content box
    add_shape(slide, x, y + Inches(0.5), Inches(6.0), Inches(2.1), LIGHT_GRAY)
    add_textbox(slide, x + Inches(0.15), y + Inches(0.55), Inches(5.7), Inches(2.0),
                content, font_size=11, color=DARK_GRAY)

add_bottom_bar(slide, 12)
add_speaker_notes(slide, """The social impact of AI surveillance extends far beyond individual privacy.
Penney's 2016 study found a significant chilling effect on Wikipedia — traffic to privacy-sensitive
articles declined by 30% after the Snowden revelations, demonstrating how surveillance awareness
suppresses information-seeking behaviour.

Public trust erodes when surveillance is perceived as excessive. 'Function creep' is a major concern —
systems deployed for counterterrorism expanding to monitor protests or track benefit claimants without
public consultation.

Social inequality is deeply intertwined with surveillance. Browne (2015) documents how surveillance
infrastructure is disproportionately deployed in minority communities, while predictive policing algorithms
create feedback loops that perpetuate over-policing.

Perhaps most concerning is the normalisation of surveillance. China's Social Credit System shows the
potential endpoint of unchecked expansion. The 'nothing to hide' argument ignores that privacy has
intrinsic value — it is essential for autonomy, dignity, and democratic participation.""")


# ============================================================
# SLIDE 13: SOCIAL CASE STUDY - CHINA
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, WHITE)

add_shape(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2), DARK_BLUE)
add_textbox(slide, Inches(0.8), Inches(0.25), Inches(10), Inches(0.8),
            "Case Study: China's Social Credit & Surveillance Infrastructure",
            font_size=26, color=WHITE, bold=True)

# Left - Overview
add_textbox(slide, Inches(0.8), Inches(1.5), Inches(5.5), Inches(0.5),
            "System Overview", font_size=20, color=DARK_BLUE, bold=True)

china_overview = [
    "Over 600 million CCTV cameras deployed across China (Comparitech, 2023)",
    "Facial recognition integrated into daily life: payments, transport, building access",
    "Social Credit System assigns scores affecting individuals' access to services, travel, and employment",
    "AI-powered 'Skynet' and 'Sharp Eyes' programmes monitor public behaviour in real-time",
    "Documented use in targeting Uyghur Muslims in Xinjiang Province (Human Rights Watch, 2019)"
]
add_bullet_points(slide, Inches(0.8), Inches(2.1), Inches(5.5), Inches(2.5),
                  china_overview, font_size=14)

# Right - Lessons
add_textbox(slide, Inches(7.0), Inches(1.5), Inches(5.5), Inches(0.5),
            "Lessons for Democratic Societies", font_size=20, color=DARK_BLUE, bold=True)

lessons = [
    "Demonstrates the 'slippery slope' from security surveillance to social control",
    "Absence of legal safeguards enables authoritarian applications of AI",
    "Technology designed for security can be repurposed for political suppression",
    "Western technology companies supplied components to these systems, raising complicity questions (Mozur, 2019)",
    "Highlights the critical need for regulatory frameworks before deployment, not after"
]
add_bullet_points(slide, Inches(7.0), Inches(2.1), Inches(5.5), Inches(2.5),
                  lessons, font_size=14)

# Key quote
add_shape(slide, Inches(0.8), Inches(5.0), Inches(11.7), Inches(1.0), LIGHT_GRAY)
add_textbox(slide, Inches(1.0), Inches(5.1), Inches(11.3), Inches(0.8),
            '"The same technologies used to identify criminals can be used to identify dissidents. '
            'The question is not whether technology can be used for surveillance, but who controls it '
            'and what safeguards exist." — Zuboff, S. (2019) The Age of Surveillance Capitalism',
            font_size=14, color=DARK_GRAY)

# Connection box
add_shape(slide, Inches(0.8), Inches(6.1), Inches(11.7), Inches(0.7), RED_ACCENT)
add_textbox(slide, Inches(1.0), Inches(6.15), Inches(11.3), Inches(0.6),
            "UK Context: The UK has the highest per-capita CCTV density in the Western world. Without robust "
            "legal and ethical safeguards, the infrastructure for similar social control mechanisms already exists "
            "(Big Brother Watch, 2022).",
            font_size=13, color=WHITE)

add_bottom_bar(slide, 13)
add_speaker_notes(slide, """China's surveillance infrastructure provides a critical case study of what
happens when AI surveillance is deployed without democratic oversight. With over 600 million cameras
and the Social Credit System, China demonstrates the endpoint of unchecked surveillance expansion.
The system has been documented by Human Rights Watch as being used to target Uyghur Muslims
in Xinjiang through racial profiling.

Crucially, Western technology companies supplied components to these systems — as reported by
Mozur in the New York Times, companies like Intel, Nvidia, and others provided the hardware and
software that enabled mass surveillance.

For democratic societies, this is a warning. The UK already has the infrastructure — 5.2 million CCTV
cameras. Big Brother Watch has documented the expansion of facial recognition trials without adequate
safeguards. The lesson is clear: legal and ethical frameworks must precede technology deployment,
not follow it.""")


# ============================================================
# SLIDE 14: SECTION DIVIDER - PROFESSIONAL CONCERNS
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_section_header(slide, "Section 4: Professional Concerns",
                   "Codes of Conduct, Responsibility, and Accountability")
add_bottom_bar(slide, 14)


# ============================================================
# SLIDE 15: PROFESSIONAL CONCERNS - CODES OF CONDUCT
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, WHITE)

add_shape(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2), DARK_BLUE)
add_textbox(slide, Inches(0.8), Inches(0.25), Inches(10), Inches(0.8),
            "Professional Concerns: Codes of Conduct & Accountability",
            font_size=26, color=WHITE, bold=True)

# BCS Code
add_shape(slide, Inches(0.5), Inches(1.5), Inches(3.9), Inches(5.0), LIGHT_GRAY)
add_shape(slide, Inches(0.5), Inches(1.5), Inches(3.9), Inches(0.6), MED_BLUE)
add_textbox(slide, Inches(0.7), Inches(1.55), Inches(3.5), Inches(0.5),
            "BCS Code of Conduct", font_size=16, color=WHITE, bold=True)

bcs_items = [
    "Public Interest: Members shall have due regard for public health, privacy, security and wellbeing of others",
    "Professional Competence: Obligation to understand the impact of AI systems they develop or deploy",
    "Duty to Relevant Authority: Report concerns about surveillance misuse to appropriate bodies",
    "Professional Integrity: Reject tasks that conflict with ethical standards",
    "Application to AI Surveillance: BCS members deploying facial recognition must ensure compliance with all four principles"
]
add_bullet_points(slide, Inches(0.6), Inches(2.3), Inches(3.7), Inches(4.0),
                  bcs_items, font_size=11, bold_first=True, spacing=Pt(10))

# ACM Code
add_shape(slide, Inches(4.7), Inches(1.5), Inches(3.9), Inches(5.0), LIGHT_GRAY)
add_shape(slide, Inches(4.7), Inches(1.5), Inches(3.9), Inches(0.6), LIGHT_BLUE)
add_textbox(slide, Inches(4.9), Inches(1.55), Inches(3.5), Inches(0.5),
            "ACM Code of Ethics (2018)", font_size=16, color=WHITE, bold=True)

acm_items = [
    "Principle 1.1: Contribute to society and to human well-being, acknowledging all people as stakeholders",
    "Principle 1.2: Avoid harm — computing professionals have an obligation to minimise negative consequences",
    "Principle 1.4: Be fair and take action not to discriminate, directly relevant to algorithmic bias",
    "Principle 1.6: Respect privacy — give special attention to data that allows identification of individuals",
    "Principle 2.5: Give comprehensive assessments of computer systems and their impacts, including risks"
]
add_bullet_points(slide, Inches(4.8), Inches(2.3), Inches(3.7), Inches(4.0),
                  acm_items, font_size=11, bold_first=True, spacing=Pt(10))

# IEEE
add_shape(slide, Inches(8.9), Inches(1.5), Inches(3.9), Inches(5.0), LIGHT_GRAY)
add_shape(slide, Inches(8.9), Inches(1.5), Inches(3.9), Inches(0.6), RGBColor(0x2C, 0x3E, 0x50))
add_textbox(slide, Inches(9.1), Inches(1.55), Inches(3.5), Inches(0.5),
            "IEEE Ethically Aligned Design", font_size=16, color=WHITE, bold=True)

ieee_items = [
    "Human Rights: AI/AS shall be created and operated to respect, promote, and protect internationally recognised human rights",
    "Well-being: Prioritise metrics of well-being in AI system design and development",
    "Accountability: Ensure AI systems are designed to be auditable and accountable",
    "Transparency: Basis of a particular AI decision should always be discoverable",
    "Awareness of Misuse: Engineers must consider potential misuse and dual-use of surveillance AI"
]
add_bullet_points(slide, Inches(9.0), Inches(2.3), Inches(3.7), Inches(4.0),
                  ieee_items, font_size=11, bold_first=True, spacing=Pt(10))

add_bottom_bar(slide, 15)
add_speaker_notes(slide, """Professional codes of conduct provide essential guidance for IT practitioners
working with surveillance technologies. The BCS Code of Conduct emphasises four key areas: public
interest, professional competence, duty to relevant authority, and professional integrity. All four are
directly engaged when deploying AI surveillance — practitioners must consider public impact, understand
the technology's implications, report concerns, and refuse unethical tasks.

The ACM Code of Ethics, updated in 2018, is particularly relevant. Principle 1.4 on fairness directly
addresses algorithmic bias, while Principle 1.6 on privacy calls for special attention to biometric data.
Principle 2.5 requires comprehensive risk assessments.

IEEE's Ethically Aligned Design framework adds emphasis on human rights, accountability, and
transparency. It explicitly states that AI systems must be auditable and that engineers must consider
potential misuse.

These codes collectively establish that IT professionals have both moral and professional obligations
when working with surveillance technology.""")


# ============================================================
# SLIDE 16: PROFESSIONAL ACCOUNTABILITY
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, WHITE)

add_shape(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2), DARK_BLUE)
add_textbox(slide, Inches(0.8), Inches(0.25), Inches(10), Inches(0.8),
            "Professional Accountability & Whistleblowing", font_size=28, color=WHITE, bold=True)

# Left side - accountability challenges
add_textbox(slide, Inches(0.8), Inches(1.5), Inches(5.6), Inches(0.5),
            "Accountability Challenges in AI Surveillance", font_size=18, color=DARK_BLUE, bold=True)

accountability_items = [
    "Accountability Gap: When AI systems make errors (e.g., wrongful identification), it is often unclear who bears responsibility — the developer, deployer, or the AI itself (Floridi et al., 2018)",
    "Opacity of Algorithms: 'Black box' AI systems make it difficult to audit decisions or explain outcomes to affected individuals",
    "Diffusion of Responsibility: Complex supply chains in AI development allow each actor to deflect accountability",
    "Professional Obligation: IT professionals must advocate for explainable AI (XAI) and meaningful human oversight",
    "Ethical Courage: Professionals may face pressure from employers or governments to deploy surveillance without adequate safeguards"
]
add_bullet_points(slide, Inches(0.8), Inches(2.1), Inches(5.6), Inches(3.5),
                  accountability_items, font_size=13, bold_first=True)

# Right side - Whistleblowing
add_shape(slide, Inches(7.0), Inches(1.5), Inches(5.5), Inches(5.0), LIGHT_GRAY)
add_textbox(slide, Inches(7.2), Inches(1.6), Inches(5.1), Inches(0.5),
            "Whistleblowing: Edward Snowden (2013)", font_size=18, color=RED_ACCENT, bold=True)

snowden_items = [
    "Revealed NSA mass surveillance programmes (PRISM, XKeyscore) collecting data from millions globally",
    "Exposed collaboration between tech companies and intelligence agencies without public knowledge",
    "Demonstrated the gap between public assurances and actual surveillance practices",
    "Sparked global debate on surveillance, privacy, and government accountability",
    "Led to legislative reforms including the USA FREEDOM Act (2015) and the EU's strengthened data protection framework"
]
add_bullet_points(slide, Inches(7.2), Inches(2.2), Inches(5.0), Inches(2.5),
                  snowden_items, font_size=13)

# Professional dilemma box
add_shape(slide, Inches(7.2), Inches(4.8), Inches(5.0), Inches(1.5), MED_BLUE)
add_textbox(slide, Inches(7.4), Inches(4.85), Inches(4.6), Inches(0.4),
            "The Professional Dilemma", font_size=14, color=WHITE, bold=True)
add_textbox(slide, Inches(7.4), Inches(5.2), Inches(4.6), Inches(1.0),
            "IT professionals may face conflicts between employer demands and ethical obligations. "
            "Professional codes require acting in the public interest, but whistleblowing carries "
            "significant personal risk. Organisations must establish ethical reporting mechanisms "
            "(Tavani, 2016).",
            font_size=12, color=WHITE)

add_bottom_bar(slide, 16)
add_speaker_notes(slide, """Accountability is a critical professional concern. Floridi et al. describe the
'accountability gap' — when AI makes errors, responsibility is unclear. In the Robert Williams case,
who was liable? The software developer? The police force? The vendor?

The opacity of AI algorithms compounds this. Black box systems resist auditing, making it impossible
to explain decisions to affected individuals — a direct violation of GDPR Article 22.

Edward Snowden's revelations in 2013 exemplify the professional dilemma. He revealed massive
surveillance programmes that violated the public trust. This case raises fundamental questions: When
does professional duty to report override institutional loyalty? BCS and ACM codes both require acting
in the public interest, but whistleblowing carries enormous personal risk. Snowden fled the US and
remains in exile.

This highlights the need for organisations to establish ethical reporting mechanisms — as Tavani argues,
structures must exist that allow professionals to raise concerns without career-ending consequences.""")


# ============================================================
# SLIDE 17: SECTION DIVIDER - RECOMMENDATIONS
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_section_header(slide, "Section 5: Recommendations",
                   "Evidence-Based Solutions for Responsible AI Surveillance")
add_bottom_bar(slide, 17)


# ============================================================
# SLIDE 18: RECOMMENDATIONS
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, WHITE)

add_shape(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2), DARK_BLUE)
add_textbox(slide, Inches(0.8), Inches(0.25), Inches(10), Inches(0.8),
            "Recommendations for Responsible AI Surveillance",
            font_size=28, color=WHITE, bold=True)

# Recommendation boxes - 2x3 grid
recs = [
    ("1. Mandatory Algorithmic\n   Impact Assessments",
     "Require comprehensive impact assessments before deploying AI surveillance, modelled on the "
     "EU AI Act's approach. Assessments should evaluate bias, proportionality, and human rights impact "
     "(Ada Lovelace Institute, 2022).",
     MED_BLUE),
    ("2. Independent Oversight\n   Bodies",
     "Establish independent regulatory bodies with authority to audit, approve, and suspend AI surveillance "
     "deployments. The UK Biometrics Commissioner's role should be strengthened with enforcement powers "
     "(Surveillance Camera Commissioner, 2023).",
     LIGHT_BLUE),
    ("3. Transparency &\n   Explainability Standards",
     "Mandate that all AI surveillance systems provide meaningful explanations for decisions. Deploy "
     "Explainable AI (XAI) frameworks to ensure affected individuals can understand and challenge "
     "automated decisions (Floridi et al., 2018).",
     RGBColor(0x2C, 0x3E, 0x50)),
    ("4. Bias Auditing &\n   Testing Protocols",
     "Implement mandatory bias testing across demographic groups before deployment, following the "
     "Gender Shades methodology. Regular post-deployment audits should be required with public "
     "reporting of accuracy disparities (Raji et al., 2020).",
     RED_ACCENT),
    ("5. Privacy by Design\n   Integration",
     "Embed privacy protections into the architecture of surveillance systems from inception, as required "
     "by GDPR Article 25. Include data minimisation, purpose limitation, retention limits, and automatic "
     "deletion protocols (Cavoukian, 2011).",
     ACCENT_ORANGE),
    ("6. Public Engagement &\n   Democratic Accountability",
     "Require meaningful public consultation before deploying surveillance in communities. Citizens "
     "should have input on where, when, and how AI surveillance is used, with accessible redress "
     "mechanisms for those affected (Big Brother Watch, 2022).",
     GREEN_ACCENT),
]

for i, (title, content, color) in enumerate(recs):
    col = i % 3
    row = i // 3
    x = Inches(0.5) + Inches(col * 4.2)
    y = Inches(1.4) + Inches(row * 2.8)

    # Title
    add_shape(slide, x, y, Inches(3.95), Inches(0.7), color)
    add_textbox(slide, x + Inches(0.15), y + Inches(0.05), Inches(3.65), Inches(0.6),
                title, font_size=13, color=WHITE, bold=True)
    # Content
    add_shape(slide, x, y + Inches(0.7), Inches(3.95), Inches(1.9), LIGHT_GRAY)
    add_textbox(slide, x + Inches(0.1), y + Inches(0.75), Inches(3.75), Inches(1.8),
                content, font_size=11, color=DARK_GRAY)

add_bottom_bar(slide, 18)
add_speaker_notes(slide, """These six recommendations are grounded in research evidence and
address the identified ethical, legal, social, and professional concerns.

First, mandatory algorithmic impact assessments — the Ada Lovelace Institute recommends these as
standard practice before any deployment. The EU AI Act provides a model framework.

Second, independent oversight — the current Biometrics Commissioner lacks enforcement powers.
A strengthened body with authority to suspend deployments is essential.

Third, transparency — Floridi et al. argue that meaningful explainability is a prerequisite for
accountability. Black box systems must be replaced with explainable AI frameworks.

Fourth, bias auditing — Raji et al. at the Algorithmic Justice League have developed methodologies
for systematic bias testing that should be mandatory.

Fifth, privacy by design — Cavoukian's framework, now embedded in GDPR Article 25, must be
integrated from the earliest design stages, not retrofitted.

Sixth, public engagement — democratic societies must involve citizens in decisions about surveillance.
Big Brother Watch advocates for community consent models.""")


# ============================================================
# SLIDE 19: ETHICAL APPROACH & PROFESSIONAL DEVELOPMENT
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, WHITE)

add_shape(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2), DARK_BLUE)
add_textbox(slide, Inches(0.8), Inches(0.25), Inches(10), Inches(0.8),
            "Importance of Ethical Approach & Professional Development",
            font_size=26, color=WHITE, bold=True)

# Why ethics matter
add_textbox(slide, Inches(0.8), Inches(1.5), Inches(5.6), Inches(0.5),
            "Why an Ethical Approach is Essential", font_size=20, color=DARK_BLUE, bold=True)
add_shape(slide, Inches(0.8), Inches(2.0), Inches(5.6), Inches(0.04), ACCENT_ORANGE)

ethics_items = [
    "Public Trust: Ethical AI deployment builds and maintains public confidence in technology and institutions (Floridi et al., 2018)",
    "Legal Compliance: Ethical design anticipates and exceeds regulatory requirements, reducing legal risk and reputational damage",
    "Human Rights Protection: Ethical frameworks ensure AI surveillance respects fundamental rights to privacy, dignity, and non-discrimination",
    "Sustainable Innovation: Technology that is ethically grounded is more likely to achieve long-term adoption and social acceptance (IEEE, 2019)",
    "Preventing Harm: Proactive ethical consideration prevents harms that are costly and difficult to reverse once deployed"
]
add_bullet_points(slide, Inches(0.8), Inches(2.2), Inches(5.6), Inches(3.5),
                  ethics_items, font_size=13, bold_first=True)

# Professional Development
add_textbox(slide, Inches(7.0), Inches(1.5), Inches(5.5), Inches(0.5),
            "Impact on Professional Development", font_size=20, color=DARK_BLUE, bold=True)
add_shape(slide, Inches(7.0), Inches(2.0), Inches(5.5), Inches(0.04), ACCENT_ORANGE)

prof_items = [
    "Career Growth: Professionals with ethical competence are increasingly valued as organisations face regulatory scrutiny; ethical AI specialists are in high demand (BCS, 2023)",
    "Improved Decision-Making: Ethical frameworks provide structured approaches to navigate complex dilemmas, improving the quality and defensibility of technical decisions (Tavani, 2016)",
    "Accountability & Leadership: Demonstrating ethical commitment positions professionals as trusted leaders who can bridge technical and governance domains",
    "Continuous Professional Development: BCS requires ongoing CPD including ethical awareness; staying current with evolving standards enhances career progression",
    "Industry Reputation: Ethical practitioners enhance the reputation of the IT profession as a whole, countering public scepticism about technology's societal impact"
]
add_bullet_points(slide, Inches(7.0), Inches(2.2), Inches(5.5), Inches(3.5),
                  prof_items, font_size=13, bold_first=True)

# Key takeaway box
add_shape(slide, Inches(0.8), Inches(5.9), Inches(11.7), Inches(0.9), MED_BLUE)
add_textbox(slide, Inches(1.0), Inches(5.95), Inches(11.3), Inches(0.8),
            "Key Insight: Ethical practice is not a constraint on innovation — it is a foundation for sustainable, trustworthy "
            "technology that serves both organisational goals and societal well-being. IT professionals who embed ethics into their "
            "practice are better equipped for leadership roles in an increasingly regulated and scrutinised industry.",
            font_size=14, color=WHITE, bold=True)

add_bottom_bar(slide, 19)
add_speaker_notes(slide, """Adopting an ethical approach to AI surveillance is not merely a moral
imperative — it is essential for professional development and career success.

On the ethical side: public trust depends on responsible deployment. The Bridges case showed what
happens when ethics are overlooked — legal defeat, reputational damage, and erosion of public trust.
Ethical design anticipates regulation rather than scrambling to comply after the fact. As IEEE's
framework argues, ethically grounded technology achieves greater social acceptance.

For professional development, the impact is tangible. The BCS requires ethical awareness as part of
continuing professional development. Organisations increasingly seek professionals who can navigate
the intersection of technology and ethics — ethical AI is now a specialist career path.

Tavani (2016) argues that ethical frameworks improve decision-making quality by providing structured
approaches to complex dilemmas. Professionals who demonstrate ethical commitment are positioned
as leaders who bridge technical and governance domains.

The key insight is that ethics and innovation are complementary, not competing. The most successful
AI deployments are those that earn public trust through transparency, fairness, and accountability.""")


# ============================================================
# SLIDE 20: PROFESSIONAL DEVELOPMENT CONTINUED
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, WHITE)

add_shape(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2), DARK_BLUE)
add_textbox(slide, Inches(0.8), Inches(0.25), Inches(10), Inches(0.8),
            "Ethical Practice as a Career Enabler",
            font_size=28, color=WHITE, bold=True)

# Framework diagram - three pillars
pillars = [
    ("Enhanced Career Growth",
     [
        "Growing demand for AI Ethics Officers and Responsible AI leads",
        "BCS Chartered status requires demonstrated ethical competence",
        "Organisations value professionals who can manage regulatory risk",
        "Ethical expertise differentiates candidates in competitive job markets",
     ], GREEN_ACCENT),
    ("Improved Decision-Making",
     [
        "Ethical frameworks (utilitarianism, deontology, virtue ethics) provide analytical tools for complex dilemmas",
        "Structured approaches reduce the risk of costly errors in AI deployment",
        "Evidence-based decision-making builds confidence and credibility",
        "Bridges case shows consequences of ignoring ethical analysis",
     ], MED_BLUE),
    ("Promoting Accountability",
     [
        "Ethical professionals advocate for transparency and auditability in AI systems",
        "Accountability builds stakeholder trust and organisational integrity",
        "Whistleblowing protections encourage responsible disclosure of concerns",
        "Professional bodies provide frameworks for ethical escalation and reporting",
     ], ACCENT_ORANGE),
]

for i, (title, items, color) in enumerate(pillars):
    x = Inches(0.5) + Inches(i * 4.2)
    # Pillar header
    add_shape(slide, x, Inches(1.5), Inches(3.95), Inches(0.6), color)
    add_textbox(slide, x + Inches(0.2), Inches(1.55), Inches(3.55), Inches(0.5),
                title, font_size=16, color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)
    # Pillar content
    add_shape(slide, x, Inches(2.1), Inches(3.95), Inches(3.5), LIGHT_GRAY)
    add_bullet_points(slide, x + Inches(0.15), Inches(2.2), Inches(3.65), Inches(3.3),
                      items, font_size=12, spacing=Pt(10))

# Bottom insight
add_shape(slide, Inches(0.8), Inches(5.9), Inches(11.7), Inches(0.9), LIGHT_GRAY)
add_textbox(slide, Inches(1.0), Inches(5.95), Inches(11.3), Inches(0.8),
            "Lifelong Learning: The BCS, ACM, and IEEE all mandate ongoing professional development "
            "including ethical competence. As AI regulation evolves (EU AI Act, UK AI Safety Institute), "
            "professionals who invest in ethical knowledge today are preparing for the regulatory landscape "
            "of tomorrow (BCS, 2023; IEEE, 2019).",
            font_size=14, color=DARK_GRAY)

add_bottom_bar(slide, 20)
add_speaker_notes(slide, """Let me elaborate on three specific ways ethical practice enables professional
development.

First, career growth: there is growing demand for AI Ethics Officers and Responsible AI specialists.
BCS Chartered status explicitly requires demonstrated ethical competence. Professionals who can
manage regulatory risk are increasingly valued.

Second, improved decision-making: ethical frameworks — whether utilitarian cost-benefit analysis,
deontological rights-based reasoning, or virtue ethics — provide structured analytical tools. The Bridges
case demonstrates the consequences of deploying technology without ethical analysis. Evidence-based
ethical decision-making builds professional credibility.

Third, promoting accountability: ethical professionals advocate for transparent, auditable AI systems.
This builds stakeholder trust and organisational integrity. Professional bodies provide escalation
frameworks for when ethical concerns arise.

All three professional bodies — BCS, ACM, and IEEE — mandate ongoing professional development
including ethical competence. With the EU AI Act now in force and the UK AI Safety Institute operational,
the regulatory landscape demands this expertise.""")


# ============================================================
# SLIDE 21: CONCLUSION
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, WHITE)

add_shape(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2), DARK_BLUE)
add_textbox(slide, Inches(0.8), Inches(0.25), Inches(10), Inches(0.8),
            "Conclusion: Key Takeaways", font_size=32, color=WHITE, bold=True)

# Key takeaway boxes
takeaways = [
    ("Ethical", "AI surveillance raises profound ethical concerns around privacy, consent, bias, and "
     "proportionality. The Clearview AI case and Gender Shades study demonstrate real-world harm "
     "when ethical principles are ignored.", RED_ACCENT),
    ("Legal", "Existing legislation (GDPR, Human Rights Act, EU AI Act) provides a framework, but the "
     "Bridges case shows enforcement gaps remain. Legal compliance must be embedded at the design stage, "
     "not treated as an afterthought.", MED_BLUE),
    ("Social", "AI surveillance disproportionately impacts marginalised communities, chills free expression, "
     "and risks normalising mass monitoring. China's Social Credit System illustrates the endpoint of "
     "unchecked surveillance expansion.", ACCENT_ORANGE),
    ("Professional", "IT professionals bear direct responsibility. BCS, ACM, and IEEE codes require acting "
     "in the public interest, ensuring fairness, and maintaining accountability. Ethical competence enhances "
     "career development and professional standing.", GREEN_ACCENT),
]

for i, (label, content, color) in enumerate(takeaways):
    y = Inches(1.5) + Inches(i * 1.3)
    # Label
    add_shape(slide, Inches(0.8), y, Inches(1.5), Inches(1.1), color)
    add_textbox(slide, Inches(0.85), y + Inches(0.3), Inches(1.4), Inches(0.5),
                label, font_size=18, color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)
    # Content
    add_shape(slide, Inches(2.3), y, Inches(10.2), Inches(1.1), LIGHT_GRAY)
    add_textbox(slide, Inches(2.5), y + Inches(0.1), Inches(9.8), Inches(0.9),
                content, font_size=13, color=DARK_GRAY)

# Final statement
add_shape(slide, Inches(0.8), Inches(6.0), Inches(11.7), Inches(0.8), DARK_BLUE)
add_textbox(slide, Inches(1.0), Inches(6.05), Inches(11.3), Inches(0.7),
            "\"The measure of a civilised society is not its capacity to surveil, but its willingness to restrain "
            "that capacity in defence of human dignity and democratic values.\"",
            font_size=15, color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)

add_bottom_bar(slide, 21)
add_speaker_notes(slide, """To conclude, AI-powered surveillance systems present some of the most
significant ethical, legal, social, and professional challenges facing IT practitioners today.

Ethically, we have seen how privacy, consent, and bias concerns create real-world harm — from
Clearview AI's mass data scraping to the documented racial bias in facial recognition systems.

Legally, while frameworks like GDPR and the EU AI Act provide foundations, the Bridges case
demonstrates that enforcement and adequate safeguards remain works in progress.

Socially, AI surveillance disproportionately impacts vulnerable communities and risks normalising
mass monitoring. China provides a cautionary tale of where unchecked surveillance can lead.

Professionally, IT practitioners bear direct responsibility. Our codes of conduct require us to act in
the public interest, and ethical competence is increasingly essential for career development.

The six recommendations I presented — impact assessments, independent oversight, transparency,
bias auditing, privacy by design, and public engagement — provide a practical framework for
responsible deployment. The question is not whether to use AI, but how to ensure it serves humanity
rather than surveilling it.""")


# ============================================================
# SLIDE 22: REFERENCES
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, WHITE)

add_shape(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2), DARK_BLUE)
add_textbox(slide, Inches(0.8), Inches(0.25), Inches(10), Inches(0.8),
            "References", font_size=32, color=WHITE, bold=True)

references = [
    "Ada Lovelace Institute (2022) Algorithmic Impact Assessment: A Case Study in Healthcare. London: Ada Lovelace Institute.",
    "BCS, The Chartered Institute for IT (2023) Code of Conduct. Available at: https://www.bcs.org/membership-and-registrations/become-a-member/bcs-code-of-conduct/ (Accessed: 10 February 2026).",
    "Big Brother Watch (2022) Face Off: The Lawless Growth of Facial Recognition in UK Policing. London: Big Brother Watch.",
    "Bridges v South Wales Police [2020] EWCA Civ 1058.",
    "Browne, S. (2015) Dark Matters: On the Surveillance of Blackness. Durham: Duke University Press.",
    "BSIA (2023) The Picture is Not Clear: How Many CCTV Cameras Are There in the UK? British Security Industry Association.",
    "Buolamwini, J. and Gebru, T. (2018) 'Gender Shades: Intersectional Accuracy Disparities in Commercial Gender Classification', Proceedings of Machine Learning Research, 81, pp. 1-15.",
    "Carnegie Endowment for International Peace (2024) The Global Expansion of AI Surveillance. Washington, DC: Carnegie Endowment.",
    "Cavoukian, A. (2011) Privacy by Design: The 7 Foundational Principles. Toronto: Information and Privacy Commissioner of Ontario.",
    "Crawford, K. (2021) Atlas of AI: Power, Politics, and the Planetary Costs of Artificial Intelligence. New Haven: Yale University Press.",
    "Ferguson, A.G. (2017) The Rise of Big Data Policing: Surveillance, Race, and the Future of Law Enforcement. New York: New York University Press.",
    "Floridi, L., Cowls, J., Beltrametti, M., Chatila, R., Chazerand, P., Dignum, V., Luetge, C., Madelin, R., Pagallo, U., Rossi, F., Schafer, B., Valcke, P. and Vayena, E. (2018) 'AI4People—An Ethical Framework for a Good AI Society', Minds and Machines, 28, pp. 689-707.",
    "Foucault, M. (1977) Discipline and Punish: The Birth of the Prison. Translated by A. Sheridan. London: Penguin Books.",
    "Human Rights Watch (2019) China's Algorithms of Repression: Reverse Engineering a Xinjiang Police Mass Surveillance App. New York: Human Rights Watch.",
    "ICO (2022) ICO Fines Facial Recognition Database Company Clearview AI Inc More Than £7.5 Million. Wilmslow: Information Commissioner's Office.",
    "IEEE (2019) Ethically Aligned Design: A Vision for Prioritizing Human Well-being with Autonomous and Intelligent Systems. First Edition. New York: IEEE.",
    "Lyon, D. (2018) The Culture of Surveillance: Watching as a Way of Life. Cambridge: Polity Press.",
    "Mozur, P. (2019) 'One Month, 500,000 Face Scans: How China Is Using A.I. to Profile a Minority', The New York Times, 14 April.",
    "Penney, J.W. (2016) 'Chilling Effects: Online Surveillance and Wikipedia Use', Berkeley Technology Law Journal, 31(1), pp. 117-182.",
    "Raji, I.D., Smart, A., White, R.N., Mitchell, M., Gebru, T., Hutchinson, B., Smith-Loud, J., Theron, D. and Barnes, P. (2020) 'Closing the AI Accountability Gap', Proceedings of the 2020 Conference on Fairness, Accountability, and Transparency, pp. 33-44.",
    "Surveillance Camera Commissioner (2023) Annual Report 2022-2023. London: Home Office.",
    "Tavani, H.T. (2016) Ethics and Technology: Controversies, Questions, and Strategies for Ethical Computing. 5th edn. Hoboken, NJ: Wiley.",
    "Zuboff, S. (2019) The Age of Surveillance Capitalism: The Fight for a Human Future at the New Frontier of Power. London: Profile Books.",
]

# Create references text box with smaller font
txBox = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(12.3), Inches(5.6))
tf = txBox.text_frame
tf.word_wrap = True

for i, ref in enumerate(references):
    if i == 0:
        p = tf.paragraphs[0]
    else:
        p = tf.add_paragraph()
    p.text = ref
    p.font.size = Pt(9)
    p.font.color.rgb = DARK_GRAY
    p.font.name = 'Calibri'
    p.space_after = Pt(3)

add_bottom_bar(slide, 22)
add_speaker_notes(slide, """These are the academic and professional sources referenced throughout
this presentation, formatted in Harvard referencing style. All sources are from credible academic
journals, professional bodies, government reports, and authoritative institutions.
Thank you for your attention. I am now happy to take any questions.""")


# ============================================================
# SLIDE 23: Q&A
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, DARK_BLUE)

add_shape(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(0.15), ACCENT_ORANGE)

add_textbox(slide, Inches(1.5), Inches(2.5), Inches(10.5), Inches(1.2),
            "Questions & Discussion", font_size=44, color=WHITE, bold=True,
            alignment=PP_ALIGN.CENTER)

add_shape(slide, Inches(5.5), Inches(3.8), Inches(2.5), Inches(0.06), ACCENT_ORANGE)

add_textbox(slide, Inches(1.5), Inches(4.2), Inches(10.5), Inches(0.8),
            "Thank you for your attention", font_size=24, color=RGBColor(0xBB, 0xCC, 0xDD),
            alignment=PP_ALIGN.CENTER)

add_textbox(slide, Inches(1.5), Inches(5.5), Inches(10.5), Inches(0.5),
            "CIS6004 - Professional & Ethical Issues in IT",
            font_size=16, color=RGBColor(0x88, 0x99, 0xAA), alignment=PP_ALIGN.CENTER)

add_speaker_notes(slide, """Thank you for listening to my presentation on AI-Powered Surveillance
Systems. I've covered the ethical, legal, social, and professional concerns, provided evidence-based
recommendations, and discussed how ethical practice supports professional development.
I'm now happy to answer any questions you may have.""")


# ============================================================
# SAVE PRESENTATION
# ============================================================
output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "AI_Surveillance_Presentation_CIS6004.pptx")
prs.save(output_path)
print(f"Presentation saved successfully to: {output_path}")
print(f"Total slides: {len(prs.slides)}")
print("The presentation includes speaker notes for each slide.")
print("Please convert to PDF for submission.")
