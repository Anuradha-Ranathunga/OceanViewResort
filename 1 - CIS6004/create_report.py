"""
CIS6004 - Professional & Ethical Issues in IT
Report: AI-Powered Surveillance Systems - Ethical, Legal, and Professional Concerns
Generates a professional Word document (~4,000 words) for PDF conversion and Turnitin submission.
"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import os

doc = Document()

# ============================================================
# STYLES SETUP
# ============================================================
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)
style.paragraph_format.space_after = Pt(6)
style.paragraph_format.line_spacing = 1.5

# Heading styles
for level in range(1, 4):
    heading_style = doc.styles[f'Heading {level}']
    heading_style.font.name = 'Times New Roman'
    heading_style.font.color.rgb = RGBColor(0x00, 0x2B, 0x5C)
    if level == 1:
        heading_style.font.size = Pt(16)
        heading_style.font.bold = True
        heading_style.paragraph_format.space_before = Pt(18)
        heading_style.paragraph_format.space_after = Pt(10)
    elif level == 2:
        heading_style.font.size = Pt(14)
        heading_style.font.bold = True
        heading_style.paragraph_format.space_before = Pt(14)
        heading_style.paragraph_format.space_after = Pt(8)
    else:
        heading_style.font.size = Pt(12)
        heading_style.font.bold = True
        heading_style.paragraph_format.space_before = Pt(10)
        heading_style.paragraph_format.space_after = Pt(6)

# Page margins
for section in doc.sections:
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(2.54)
    section.right_margin = Cm(2.54)


def add_formatted_paragraph(doc, text, bold=False, italic=False, size=12, alignment=None, space_after=6):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.name = 'Times New Roman'
    if alignment:
        p.alignment = alignment
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.5
    return p


def add_mixed_paragraph(doc, parts, alignment=None, space_after=6):
    """Add paragraph with mixed formatting. parts = [(text, bold, italic), ...]"""
    p = doc.add_paragraph()
    for text, bold, italic in parts:
        run = p.add_run(text)
        run.font.size = Pt(12)
        run.bold = bold
        run.italic = italic
        run.font.name = 'Times New Roman'
    if alignment:
        p.alignment = alignment
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.5
    return p


# ============================================================
# TITLE PAGE
# ============================================================
for _ in range(6):
    doc.add_paragraph()

add_formatted_paragraph(doc, "AI-Powered Surveillance Systems:", bold=True, size=22,
                        alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
add_formatted_paragraph(doc, "Ethical, Legal, Professional, and Social Concerns", bold=True, size=22,
                        alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=20)

add_formatted_paragraph(doc, "CIS6004 - Professional & Ethical Issues in IT", bold=False, size=14,
                        alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
add_formatted_paragraph(doc, "Cardiff Metropolitan University", bold=False, size=14,
                        alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
add_formatted_paragraph(doc, "School of Technologies", bold=False, size=14,
                        alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
add_formatted_paragraph(doc, "Academic Year 2025/2026 | Semester 1", bold=False, size=14,
                        alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=30)

add_formatted_paragraph(doc, "[Student Name]", bold=True, size=14,
                        alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
add_formatted_paragraph(doc, "[Student ID]", bold=True, size=14,
                        alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)

doc.add_page_break()


# ============================================================
# TABLE OF CONTENTS
# ============================================================
doc.add_heading('Table of Contents', level=1)

toc_items = [
    ("1.", "Introduction and Topic Justification", "3"),
    ("2.", "Ethical Concerns", "4"),
    ("", "2.1 Privacy and Informed Consent", "4"),
    ("", "2.2 Algorithmic Bias and Discrimination", "5"),
    ("3.", "Legal Framework and Compliance", "6"),
    ("", "3.1 Key Legislation", "6"),
    ("", "3.2 Case Study: R (Bridges) v South Wales Police [2020]", "7"),
    ("4.", "Social Impact and Implications", "8"),
    ("", "4.1 Chilling Effect and Public Trust", "8"),
    ("", "4.2 Case Study: China's Social Credit System", "9"),
    ("5.", "Professional Responsibilities", "9"),
    ("", "5.1 Codes of Conduct", "9"),
    ("", "5.2 Accountability and Whistleblowing", "10"),
    ("6.", "Recommendations", "11"),
    ("7.", "Ethical Approach and Professional Development", "12"),
    ("8.", "Conclusion", "13"),
    ("", "Reference List", "14"),
]

for num, title, page in toc_items:
    is_main = num != ""
    p = doc.add_paragraph()
    run = p.add_run(f"{num} {title}" if num else f"     {title}")
    run.font.size = Pt(12)
    run.bold = is_main
    run.font.name = 'Times New Roman'
    p.paragraph_format.space_after = Pt(2)

doc.add_page_break()


# ============================================================
# 1. INTRODUCTION AND TOPIC JUSTIFICATION
# ============================================================
doc.add_heading('1. Introduction and Topic Justification', level=1)

add_mixed_paragraph(doc, [
    ("Artificial intelligence (AI) has fundamentally transformed surveillance capabilities in the twenty-first century. AI-powered surveillance systems integrate advanced technologies — including facial recognition, behavioural analytics, predictive policing algorithms, and automated number plate recognition — with traditional monitoring infrastructure to enable automated identification, tracking, and profiling of individuals across public and private spaces (Zuboff, 2019). These systems represent a significant departure from passive closed-circuit television (CCTV) monitoring, as they actively process, interpret, and act upon the data they collect, often without direct human intervention.", False, False)
])

add_mixed_paragraph(doc, [
    ("The global proliferation of AI surveillance is substantial. According to the Carnegie Endowment for International Peace (2024), over 75 countries now deploy some form of AI-enabled surveillance technology. The global market was valued at approximately $21 billion in 2023 and is projected to reach $68 billion by 2030 (MarketsandMarkets, 2024). The United Kingdom occupies a particularly significant position in this landscape, with an estimated 5.2 million CCTV cameras — the highest per-capita density in the Western world (BSIA, 2023). Several UK police forces have trialled automated facial recognition (AFR) technology in public spaces, generating significant legal and ethical debate.", False, False)
])

add_mixed_paragraph(doc, [
    ("This topic is critically relevant to IT professionals for several interconnected reasons. First, IT practitioners are directly responsible for designing, developing, deploying, and maintaining the systems that enable AI surveillance. Second, landmark research by Buolamwini and Gebru (2018) demonstrated that commercial facial recognition systems exhibit significant accuracy disparities across demographic groups, with error rates as high as 34.7% for dark-skinned women compared to 0.8% for light-skinned men. Third, the regulatory landscape is rapidly evolving, with the European Union's Artificial Intelligence Act (2024) classifying real-time biometric identification as 'high-risk AI' and imposing stringent compliance requirements. IT professionals who fail to understand these ethical, legal, social, and professional dimensions risk both personal liability and harm to the communities they serve.", False, False)
])

add_mixed_paragraph(doc, [
    ("This presentation critically examines the ethical, legal, social, and professional concerns associated with AI-powered surveillance systems, drawing upon established ethical theories, current legislation, professional codes of conduct, and real-world case studies. It subsequently offers evidence-based recommendations and discusses the importance of an ethical approach to professional development in information technology.", False, False)
])


# ============================================================
# 2. ETHICAL CONCERNS
# ============================================================
doc.add_heading('2. Ethical Concerns', level=1)

doc.add_heading('2.1 Privacy and Informed Consent', level=2)

add_mixed_paragraph(doc, [
    ("The deployment of AI surveillance systems raises profound ethical concerns regarding privacy and informed consent. Mass surveillance, by its nature, captures the biometric data of all individuals within its range — the vast majority of whom are not suspected of any wrongdoing. Lyon (2018) characterises this as the emergence of a 'surveillance culture' in which pervasive monitoring becomes normalised and expected. This normalisation fundamentally alters the relationship between the individual and the state, shifting the burden from the state demonstrating cause for surveillance to the individual accepting surveillance as a condition of participation in public life.", False, False)
])

add_mixed_paragraph(doc, [
    ("From a deontological perspective, mass biometric surveillance is inherently problematic. Kantian ethics holds that individuals must be treated as ends in themselves, never merely as means to an end (Tavani, 2016). When AI surveillance systems process individuals' biometric data without their knowledge or consent, they instrumentalise those individuals — reducing them to data points in service of security objectives. This represents a fundamental violation of human autonomy and dignity.", False, False)
])

add_mixed_paragraph(doc, [
    ("The issue of informed consent is particularly acute. Research by Big Brother Watch (2022) found that citizens are rarely notified when entering areas monitored by facial recognition technology, and no meaningful opt-out mechanism exists in public spaces. Unlike other forms of personal data, biometric data is uniquely sensitive — while a compromised password can be changed, facial features cannot. Foucault's (1977) concept of the panopticon is directly applicable: the awareness of potential surveillance, whether or not actual observation is occurring, produces a 'chilling effect' that alters behaviour and inhibits free expression.", False, False)
])

add_mixed_paragraph(doc, [
    ("The Clearview AI case exemplifies these concerns. Clearview AI scraped over 30 billion facial images from social media platforms and websites without individuals' knowledge or consent, creating a facial recognition database used by law enforcement agencies globally. In 2022, the UK Information Commissioner's Office (ICO) fined Clearview AI £7.5 million for unlawful data processing and ordered the deletion of UK residents' data (ICO, 2022). This case demonstrates the significant gap between technological capability and ethical responsibility — simply because data can be collected does not mean it should be.", False, False)
])

add_mixed_paragraph(doc, [
    ("However, a utilitarian perspective complicates this analysis. Proponents of AI surveillance argue that the aggregate benefit to public safety — through the prevention and detection of crime and terrorism — may justify the infringement of individual privacy rights. The ethical challenge lies in determining proportionality: at what point do the cumulative costs to privacy, autonomy, and civil liberties outweigh the security benefits? This tension remains unresolved and lies at the heart of contemporary ethical debate surrounding surveillance technologies (Floridi ", False, False),
    ("et al.", False, True),
    ("., 2018).", False, False)
])


doc.add_heading('2.2 Algorithmic Bias and Discrimination', level=2)

add_mixed_paragraph(doc, [
    ("Algorithmic bias represents one of the most ethically significant concerns in AI surveillance. The landmark Gender Shades study by Buolamwini and Gebru (2018) evaluated commercial facial recognition systems from major technology companies and found dramatic accuracy disparities across intersectional demographic groups. Systems achieved error rates of just 0.8% for lighter-skinned males but 34.7% for darker-skinned females — a disparity of over forty-fold. This finding demonstrated that facial recognition technology does not affect all populations equally; rather, it systematically disadvantages those who are already marginalised.", False, False)
])

add_mixed_paragraph(doc, [
    ("The real-world consequences of algorithmic bias are severe. In 2020, Robert Williams of Detroit, Michigan, became the first known individual in the United States to be wrongfully arrested on the basis of a false facial recognition match. Williams, an African American man, was detained for thirty hours for a shoplifting offence he did not commit, based solely on an erroneous algorithmic identification (ACLU, 2020). This case illustrates the direct human cost of deploying biased surveillance technology without adequate safeguards.", False, False)
])

add_mixed_paragraph(doc, [
    ("Crawford (2021) explains algorithmic bias as a structural problem rooted in training data. When facial recognition systems are trained predominantly on datasets that overrepresent lighter-skinned individuals, they inevitably perform less accurately on underrepresented groups. This is not a mere technical glitch but a reflection of deeper systemic inequalities in the data collection process. Furthermore, Ferguson (2017) demonstrates that predictive policing algorithms create dangerous feedback loops: by directing police resources to historically over-policed communities — disproportionately minority neighbourhoods — these systems generate more arrests in those areas, which in turn reinforces the algorithm's prediction that those areas are high-crime, creating a self-fulfilling prophecy.", False, False)
])

add_mixed_paragraph(doc, [
    ("These findings engage the ethical principle of justice and fairness. The IEEE's Ethically Aligned Design framework (2019) explicitly states that autonomous and intelligent systems must not discriminate on the basis of protected characteristics. When AI surveillance systems systematically produce higher error rates for specific demographic groups, they violate this principle and risk entrenching existing social inequalities through the veneer of technological objectivity.", False, False)
])


# ============================================================
# 3. LEGAL FRAMEWORK
# ============================================================
doc.add_heading('3. Legal Framework and Compliance', level=1)

doc.add_heading('3.1 Key Legislation', level=2)

add_mixed_paragraph(doc, [
    ("The legal framework governing AI surveillance is complex and evolving rapidly. Several key pieces of legislation are directly relevant to the deployment of AI-powered surveillance systems in the United Kingdom and the European Union.", False, False)
])

add_mixed_paragraph(doc, [
    ("The ", False, False),
    ("General Data Protection Regulation (GDPR, 2018)", True, False),
    (" classifies biometric data as 'special category data' under Article 9, requiring explicit consent for processing. Article 5 establishes the principle of data minimisation, requiring that personal data collection be limited to what is necessary for the specified purpose. Critically, Article 22 provides individuals with the right not to be subject to decisions based solely on automated processing that produce legal effects or similarly significantly affect them. Violations of the GDPR can result in fines of up to €20 million or 4% of global annual turnover, whichever is higher. For organisations deploying facial recognition, this creates significant compliance obligations, particularly regarding the lawful basis for processing biometric data at scale.", False, False)
])

add_mixed_paragraph(doc, [
    ("The ", False, False),
    ("UK Data Protection Act 2018", True, False),
    (" transposes GDPR principles into domestic law and governs the lawful basis for data processing within the United Kingdom. The Information Commissioner's Office (ICO) serves as the supervisory authority with powers to investigate, issue enforcement notices, and impose financial penalties. Part 3 of the Act contains specific provisions for law enforcement processing, which are directly relevant to police use of facial recognition technology.", False, False)
])

add_mixed_paragraph(doc, [
    ("The ", False, False),
    ("EU Artificial Intelligence Act (2024)", True, False),
    (" represents the world's first comprehensive regulatory framework for artificial intelligence. It adopts a risk-based classification system in which real-time remote biometric identification systems used in publicly accessible spaces are classified as 'high-risk' and subject to stringent requirements including mandatory conformity assessments, transparency obligations, human oversight requirements, and detailed technical documentation. The Act also prohibits certain AI practices entirely, including social scoring systems that evaluate individuals based on their social behaviour.", False, False)
])

add_mixed_paragraph(doc, [
    ("Finally, ", False, False),
    ("Article 8 of the European Convention on Human Rights", True, False),
    (", enshrined in UK law through the Human Rights Act 1998, protects the right to respect for private and family life. Any interference with this right by a public authority must be 'in accordance with the law', pursue a 'legitimate aim', and be 'necessary in a democratic society' — establishing a proportionality test that has been directly applied to police use of facial recognition technology.", False, False)
])


doc.add_heading('3.2 Case Study: R (Bridges) v South Wales Police [2020]', level=2)

add_mixed_paragraph(doc, [
    ("The case of ", False, False),
    ("R (Bridges) v South Wales Police [2020] EWCA Civ 1058", False, True),
    (" is the most significant UK legal ruling on automated facial recognition to date. Ed Bridges, a civil liberties campaigner from Cardiff, challenged South Wales Police's deployment of AFR technology in public spaces after his face was scanned while shopping in central Cardiff and while attending a peaceful protest. The Court of Appeal ruled that the police use of AFR was unlawful on three grounds.", False, False)
])

add_mixed_paragraph(doc, [
    ("First, the Court found that there was an ", False, False),
    ("insufficient legal framework", True, False),
    (" governing the use of AFR. There were no clear legal rules specifying who could be placed on a watchlist, where AFR could be deployed, or what criteria should govern its use. Second, the Court held that the police had failed to conduct an adequate ", False, False),
    ("proportionality assessment", True, False),
    (". The police did not sufficiently evaluate whether the deployment of AFR was proportionate to the legitimate aim pursued, as required under Article 8 ECHR. Third, the Court found that the police had breached their ", False, False),
    ("public sector equality duty", True, False),
    (" by failing to take reasonable steps to investigate whether AFR technology had a disproportionate impact on the basis of race or sex (Bridges v South Wales Police [2020] EWCA Civ 1058).", False, False)
])

add_mixed_paragraph(doc, [
    ("This ruling carries significant implications for IT professionals. It establishes that technology deployment without an adequate legal framework is unlawful; that algorithmic impact assessments are legally required, not merely best practice; and that legal compliance must be considered at the design stage of technology development, not as an afterthought. The Bridges judgment directly supports the concept of 'privacy by design' mandated by GDPR Article 25 and reinforces the obligation of IT professionals to consider the human rights impact of the systems they create and deploy.", False, False)
])


# ============================================================
# 4. SOCIAL IMPACT
# ============================================================
doc.add_heading('4. Social Impact and Implications', level=1)

doc.add_heading('4.1 Chilling Effect, Public Trust, and Social Inequality', level=2)

add_mixed_paragraph(doc, [
    ("The social impact of AI surveillance extends significantly beyond individual privacy concerns. Research by Penney (2016) provided empirical evidence of the 'chilling effect' of surveillance awareness on behaviour. Analysing Wikipedia traffic data following the 2013 Snowden revelations about mass surveillance programmes, Penney found a statistically significant 30% decline in traffic to articles on privacy-sensitive topics, including those related to terrorism, security, and civil liberties. This finding demonstrates that surveillance awareness — even indirect awareness — measurably suppresses information-seeking behaviour, with implications for free expression, intellectual freedom, and democratic participation.", False, False)
])

add_mixed_paragraph(doc, [
    ("The erosion of public trust represents another significant social consequence. The Surveillance Camera Commissioner (2023) has noted that public confidence in surveillance technologies is contingent upon transparency and proportionality. When surveillance systems are perceived as excessive, opaque, or deployed without consultation, trust in both the technology and the institutions deploying it diminishes. A particularly concerning phenomenon is 'function creep' — the gradual expansion of surveillance systems beyond their original purpose. Systems initially deployed for counterterrorism may expand to monitoring protests, tracking benefit claimants, or enforcing minor regulations, without renewed public consultation or democratic oversight.", False, False)
])

add_mixed_paragraph(doc, [
    ("Social inequality is deeply intertwined with surveillance deployment. Browne (2015) documents how surveillance infrastructure is disproportionately concentrated in minority and low-income communities, a pattern she terms 'dark surveillance'. This creates a form of 'digital redlining' in which algorithmic systems reinforce geographic and racial inequalities. When combined with the documented bias in facial recognition technology, the result is that marginalised communities bear the highest costs of surveillance errors — greater exposure to monitoring, higher rates of misidentification, and increased likelihood of unjust treatment.", False, False)
])

doc.add_heading('4.2 Case Study: China\'s Social Credit and Surveillance Infrastructure', level=2)

add_mixed_paragraph(doc, [
    ("China's surveillance infrastructure provides a critical case study of AI surveillance deployed without democratic oversight or meaningful legal constraint. With over 600 million CCTV cameras and extensive facial recognition integration into daily life (Comparitech, 2023), China has constructed the most comprehensive surveillance apparatus in history. The Social Credit System assigns scores to individuals based on their behaviour, affecting access to services, travel, employment, and education.", False, False)
])

add_mixed_paragraph(doc, [
    ("Human Rights Watch (2019) has documented the use of AI surveillance technology to target Uyghur Muslims in Xinjiang Province, including mass biometric data collection, facial recognition checkpoints, and a predictive policing application that flagged individuals for investigation based on algorithmically determined 'suspicious' behaviours. Critically, Mozur (2019) reported that Western technology companies — including major semiconductor and hardware manufacturers — supplied components to these surveillance systems, raising serious questions about corporate complicity and supply chain ethics.", False, False)
])

add_mixed_paragraph(doc, [
    ("For democratic societies, China's experience serves as a warning. As Zuboff (2019, p. 382) argues, 'the same technologies used to identify criminals can be used to identify dissidents. The question is not whether technology can be used for surveillance, but who controls it and what safeguards exist.' The United Kingdom already possesses significant surveillance infrastructure; without robust legal and ethical safeguards, the technical foundations for similar social control mechanisms already exist (Big Brother Watch, 2022). This underscores the necessity of proactive regulation and ethical governance rather than reactive responses to surveillance overreach.", False, False)
])


# ============================================================
# 5. PROFESSIONAL RESPONSIBILITIES
# ============================================================
doc.add_heading('5. Professional Responsibilities', level=1)

doc.add_heading('5.1 Professional Codes of Conduct', level=2)

add_mixed_paragraph(doc, [
    ("Professional codes of conduct provide essential ethical guidance for IT practitioners working with surveillance technologies. Three major professional bodies offer frameworks directly applicable to AI surveillance.", False, False)
])

add_mixed_paragraph(doc, [
    ("The ", False, False),
    ("BCS Code of Conduct", True, False),
    (" establishes four principal obligations: the public interest, professional competence and integrity, duty to relevant authority, and duty to the profession. All four are directly engaged when developing or deploying AI surveillance systems. The public interest obligation requires members to have 'due regard for public health, privacy, security and wellbeing of others'. Professional competence requires understanding the impact of the systems being deployed. The duty to relevant authority obliges members to report concerns about surveillance misuse, while professional integrity requires refusing tasks that conflict with ethical standards (BCS, 2023).", False, False)
])

add_mixed_paragraph(doc, [
    ("The ", False, False),
    ("ACM Code of Ethics (2018)", True, False),
    (" provides more specific guidance. Principle 1.2 states that computing professionals have an obligation to minimise negative consequences of computing, including threats to health, safety, personal security, and privacy. Principle 1.4 requires professionals to be fair and take action not to discriminate — directly relevant to the demonstrated bias in facial recognition systems. Principle 1.6 mandates respect for privacy, with particular attention to data that allows identification of individuals. Principle 2.5 requires professionals to give comprehensive and thorough assessments of computer systems and their impacts, including analysis of potential risks.", False, False)
])

add_mixed_paragraph(doc, [
    ("The ", False, False),
    ("IEEE Ethically Aligned Design", True, False),
    (" framework (2019) adds emphasis on human rights, well-being, accountability, and transparency. It explicitly states that autonomous and intelligent systems 'shall be created and operated to respect, promote, and protect internationally recognised human rights'. It further requires that the basis of any AI decision be discoverable and that engineers consider potential misuse and dual-use of AI technologies. These principles create an affirmative obligation for IT professionals to anticipate and mitigate the risks of surveillance technology, not merely to comply with minimum legal requirements.", False, False)
])

doc.add_heading('5.2 Accountability and Whistleblowing', level=2)

add_mixed_paragraph(doc, [
    ("A critical professional challenge in AI surveillance is the accountability gap. Floridi ", False, False),
    ("et al.", False, True),
    (". (2018) identify the difficulty of assigning responsibility when AI systems produce erroneous or harmful outcomes. In the case of a wrongful arrest based on facial recognition, liability is unclear — does it rest with the software developer, the deploying organisation, the vendor, or the operator? The opacity of many AI systems compounds this problem; 'black box' algorithms resist audit and explanation, making it difficult to determine how a decision was reached or where an error occurred.", False, False)
])

add_mixed_paragraph(doc, [
    ("The case of Edward Snowden illustrates the professional dilemma of whistleblowing in the surveillance context. Snowden's 2013 revelations about NSA mass surveillance programmes (PRISM, XKeyscore) exposed the collection of communications data from millions of individuals globally, including collaboration between technology companies and intelligence agencies without public knowledge. His actions sparked a global debate on surveillance, privacy, and government accountability, and led to legislative reforms including the USA FREEDOM Act (2015) and strengthened European data protection frameworks. However, Snowden's personal cost was immense — he was charged under the Espionage Act and remains unable to return to the United States.", False, False)
])

add_mixed_paragraph(doc, [
    ("This case raises fundamental questions for IT professionals. Both the BCS and ACM codes require acting in the public interest, yet whistleblowing carries significant personal risk. Tavani (2016) argues that organisations bear a responsibility to establish ethical reporting mechanisms that allow professionals to raise concerns without career-ending consequences. The absence of such mechanisms creates an environment in which unethical surveillance practices can persist unchallenged, as individuals weigh the costs of disclosure against the costs of silence.", False, False)
])


# ============================================================
# 6. RECOMMENDATIONS
# ============================================================
doc.add_heading('6. Recommendations', level=1)

add_mixed_paragraph(doc, [
    ("Drawing upon the identified concerns and supporting evidence, the following six recommendations are proposed for the responsible development and deployment of AI-powered surveillance systems.", False, False)
])

add_mixed_paragraph(doc, [
    ("First, ", True, False),
    ("mandatory algorithmic impact assessments", True, False),
    (" should be required before any deployment of AI surveillance technology. Modelled on the EU AI Act's approach, these assessments should evaluate potential bias, proportionality, human rights impact, and data protection compliance. The Ada Lovelace Institute (2022) has developed frameworks for such assessments that could be adapted for UK policing and public sector use.", False, False)
])

add_mixed_paragraph(doc, [
    ("Second, ", True, False),
    ("independent oversight bodies", True, False),
    (" with genuine enforcement powers should be established. The role of the UK Biometrics Commissioner should be strengthened with the authority to audit, approve, and suspend AI surveillance deployments. The Surveillance Camera Commissioner (2023) has itself advocated for greater regulatory powers to ensure meaningful accountability.", False, False)
])

add_mixed_paragraph(doc, [
    ("Third, ", True, False),
    ("transparency and explainability standards", True, False),
    (" should be mandated for all AI surveillance systems. Deploying organisations must provide meaningful explanations for automated decisions that affect individuals. Floridi ", False, False),
    ("et al.", False, True),
    (". (2018) argue that transparency is a prerequisite for accountability; without understanding how a system reaches its conclusions, neither affected individuals nor oversight bodies can effectively challenge those conclusions.", False, False)
])

add_mixed_paragraph(doc, [
    ("Fourth, ", True, False),
    ("mandatory bias auditing and testing protocols", True, False),
    (" should be implemented prior to and following deployment. Raji ", False, False),
    ("et al.", False, True),
    (". (2020) have developed rigorous methodologies for systematic bias testing across demographic groups. These audits should be conducted by independent parties, with results publicly reported to ensure accountability.", False, False)
])

add_mixed_paragraph(doc, [
    ("Fifth, ", True, False),
    ("privacy by design", True, False),
    (" principles should be embedded into the architecture of surveillance systems from their inception. As articulated by Cavoukian (2011) and mandated by GDPR Article 25, privacy protections — including data minimisation, purpose limitation, retention limits, and automatic deletion protocols — must be integral to system design rather than retrospectively applied.", False, False)
])

add_mixed_paragraph(doc, [
    ("Sixth, ", True, False),
    ("meaningful public engagement and democratic accountability", True, False),
    (" mechanisms should be established. Communities should be consulted before AI surveillance is deployed in their neighbourhoods, with accessible redress mechanisms for those affected by surveillance errors or overreach. Big Brother Watch (2022) advocates for community consent models that give citizens genuine agency over the surveillance infrastructure in their environment.", False, False)
])


# ============================================================
# 7. ETHICAL APPROACH AND PROFESSIONAL DEVELOPMENT
# ============================================================
doc.add_heading('7. Ethical Approach and Professional Development', level=1)

add_mixed_paragraph(doc, [
    ("Adopting an ethical approach to AI surveillance is not merely a moral imperative; it is essential for the professional development and career sustainability of IT practitioners. As the regulatory landscape intensifies and public scrutiny of surveillance technology grows, ethical competence is becoming a core professional requirement rather than an optional attribute.", False, False)
])

add_mixed_paragraph(doc, [
    ("The importance of ethics in AI surveillance can be understood at multiple levels. At the societal level, ethical AI deployment builds and maintains public trust — the Bridges case demonstrated the reputational and legal consequences when ethical considerations are neglected. Floridi ", False, False),
    ("et al.", False, True),
    (". (2018) argue that public trust is a prerequisite for the sustainable adoption of AI technologies; systems that are perceived as biased, opaque, or disproportionate will face resistance regardless of their technical sophistication. At the organisational level, ethical design anticipates and exceeds regulatory requirements, reducing legal risk. Organisations that embed ethical practices into their AI development processes are better positioned to comply with the EU AI Act and similar emerging regulations. At the individual level, proactive ethical consideration prevents harms that are costly and difficult to reverse once deployed — the wrongful arrest of Robert Williams is a case in point.", False, False)
])

add_mixed_paragraph(doc, [
    ("For IT professionals specifically, ethical competence enhances career development in three interconnected ways. First, regarding ", False, False),
    ("career growth", True, False),
    (": there is increasing demand for AI Ethics Officers, Responsible AI specialists, and professionals who can navigate the intersection of technology and governance. BCS Chartered IT Professional (CITP) status explicitly requires demonstrated ethical competence, and organisations facing regulatory scrutiny increasingly value professionals who can manage compliance risk (BCS, 2023). Ethical expertise differentiates candidates in a competitive employment market.", False, False)
])

add_mixed_paragraph(doc, [
    ("Second, regarding ", False, False),
    ("improved decision-making", True, False),
    (": ethical frameworks — whether utilitarian cost-benefit analysis, deontological rights-based reasoning, or virtue ethics approaches — provide structured analytical tools for navigating complex dilemmas. Tavani (2016) argues that professionals trained in ethical reasoning make more defensible decisions, particularly in ambiguous situations where technical considerations alone are insufficient. The Bridges case illustrates the consequences of deploying technology without systematic ethical analysis; an ethically informed development process would have identified the proportionality and bias concerns before deployment.", False, False)
])

add_mixed_paragraph(doc, [
    ("Third, regarding ", False, False),
    ("promoting accountability", True, False),
    (": ethical professionals advocate for transparency, auditability, and meaningful human oversight in AI systems. This builds stakeholder trust and organisational integrity. Professional bodies provide escalation frameworks — the BCS Code of Conduct, for example, obliges members to report practices that conflict with the public interest. Professionals who demonstrate ethical leadership are positioned as trusted advisors who can bridge technical and governance domains, enhancing their professional standing and influence.", False, False)
])

add_mixed_paragraph(doc, [
    ("Furthermore, all three major professional bodies — BCS, ACM, and IEEE — mandate ongoing continuing professional development (CPD) that includes ethical awareness. As AI regulation evolves, with the EU AI Act now in force and the UK AI Safety Institute operational, professionals who invest in ethical knowledge and competence are preparing for the regulatory and professional landscape of the future. Ethics and innovation are not competing priorities; rather, ethical practice is the foundation upon which sustainable, trustworthy technology is built.", False, False)
])


# ============================================================
# 8. CONCLUSION
# ============================================================
doc.add_heading('8. Conclusion', level=1)

add_mixed_paragraph(doc, [
    ("AI-powered surveillance systems present some of the most significant ethical, legal, social, and professional challenges facing IT practitioners today. This presentation has demonstrated that the deployment of these technologies raises profound concerns across multiple dimensions.", False, False)
])

add_mixed_paragraph(doc, [
    ("Ethically, mass biometric surveillance violates principles of privacy, autonomy, and informed consent, while algorithmic bias systematically disadvantages already marginalised communities. The Clearview AI case and the Gender Shades study provide compelling evidence of the real-world harms that occur when ethical principles are subordinated to technological capability.", False, False)
])

add_mixed_paragraph(doc, [
    ("Legally, existing frameworks — including the GDPR, the Human Rights Act, and the EU AI Act — provide important protections, but the Bridges case demonstrates that significant enforcement and governance gaps remain. Legal compliance must be embedded at the design stage of surveillance technology development.", False, False)
])

add_mixed_paragraph(doc, [
    ("Socially, AI surveillance disproportionately impacts vulnerable and marginalised communities, chills free expression, and risks normalising mass monitoring. China's Social Credit System illustrates the potential endpoint of unchecked surveillance expansion, serving as a warning for democratic societies.", False, False)
])

add_mixed_paragraph(doc, [
    ("Professionally, IT practitioners bear direct responsibility. The BCS, ACM, and IEEE codes of conduct collectively establish clear obligations to act in the public interest, ensure fairness, maintain accountability, and consider the broader human rights impact of the technologies they develop. Ethical competence is increasingly essential for career development, improved decision-making, and professional leadership.", False, False)
])

add_mixed_paragraph(doc, [
    ("The six recommendations presented — mandatory impact assessments, independent oversight, transparency standards, bias auditing, privacy by design, and public engagement — provide a practical, evidence-based framework for the responsible development and deployment of AI surveillance. Ultimately, the question confronting IT professionals and society is not whether to use artificial intelligence, but how to ensure that its application in surveillance serves humanity's interests while safeguarding the fundamental rights and democratic values upon which open societies depend.", False, False)
])


# ============================================================
# REFERENCE LIST
# ============================================================
doc.add_page_break()
doc.add_heading('Reference List', level=1)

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
    "Comparitech (2023) Surveillance Camera Statistics: Which Cities Have the Most CCTV Cameras? Available at: https://www.comparitech.com/vpn-privacy/the-worlds-most-surveilled-cities/ (Accessed: 12 February 2026).",
    "Crawford, K. (2021) Atlas of AI: Power, Politics, and the Planetary Costs of Artificial Intelligence. New Haven: Yale University Press.",
    "Ferguson, A.G. (2017) The Rise of Big Data Policing: Surveillance, Race, and the Future of Law Enforcement. New York: New York University Press.",
    "Floridi, L., Cowls, J., Beltrametti, M., Chatila, R., Chazerand, P., Dignum, V., Luetge, C., Madelin, R., Pagallo, U., Rossi, F., Schafer, B., Valcke, P. and Vayena, E. (2018) 'AI4People — An Ethical Framework for a Good AI Society: Opportunities, Risks, Principles, and Recommendations', Minds and Machines, 28, pp. 689-707.",
    "Foucault, M. (1977) Discipline and Punish: The Birth of the Prison. Translated by A. Sheridan. London: Penguin Books.",
    "Human Rights Watch (2019) China's Algorithms of Repression: Reverse Engineering a Xinjiang Police Mass Surveillance App. New York: Human Rights Watch.",
    "ICO (2022) ICO Fines Facial Recognition Database Company Clearview AI Inc More Than £7.5 Million. Wilmslow: Information Commissioner's Office.",
    "IEEE (2019) Ethically Aligned Design: A Vision for Prioritizing Human Well-being with Autonomous and Intelligent Systems. First Edition. New York: IEEE.",
    "Lyon, D. (2018) The Culture of Surveillance: Watching as a Way of Life. Cambridge: Polity Press.",
    "MarketsandMarkets (2024) AI in Video Surveillance Market — Global Forecast to 2030. Pune: MarketsandMarkets.",
    "Mozur, P. (2019) 'One Month, 500,000 Face Scans: How China Is Using A.I. to Profile a Minority', The New York Times, 14 April.",
    "Penney, J.W. (2016) 'Chilling Effects: Online Surveillance and Wikipedia Use', Berkeley Technology Law Journal, 31(1), pp. 117-182.",
    "Raji, I.D., Smart, A., White, R.N., Mitchell, M., Gebru, T., Hutchinson, B., Smith-Loud, J., Theron, D. and Barnes, P. (2020) 'Closing the AI Accountability Gap: Defining an End-to-End Framework for Internal Algorithmic Auditing', Proceedings of the 2020 Conference on Fairness, Accountability, and Transparency, pp. 33-44.",
    "Surveillance Camera Commissioner (2023) Annual Report 2022-2023. London: Home Office.",
    "Tavani, H.T. (2016) Ethics and Technology: Controversies, Questions, and Strategies for Ethical Computing. 5th edn. Hoboken, NJ: Wiley.",
    "Zuboff, S. (2019) The Age of Surveillance Capitalism: The Fight for a Human Future at the New Frontier of Power. London: Profile Books.",
]

for ref in references:
    p = doc.add_paragraph()
    run = p.add_run(ref)
    run.font.size = Pt(11)
    run.font.name = 'Times New Roman'
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.5
    # Hanging indent
    p.paragraph_format.left_indent = Cm(1.27)
    p.paragraph_format.first_line_indent = Cm(-1.27)


# ============================================================
# SAVE DOCUMENT
# ============================================================
output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "AI_Surveillance_Report_CIS6004.docx")
doc.save(output_path)
print(f"Report saved successfully to: {output_path}")

# Word count estimation
import re
total_text = []
for para in doc.paragraphs:
    total_text.append(para.text)
all_text = ' '.join(total_text)
word_count = len(re.findall(r'\b\w+\b', all_text))
print(f"Estimated word count: {word_count}")
print("Please open in Word and save as PDF for submission.")
