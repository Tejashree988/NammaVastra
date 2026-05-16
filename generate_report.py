import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import os
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

OUTPUT_DIR = r"C:\Users\Sahil\AndroidStudioProjects\NammaVastra1"
DIAGRAM_DIR = os.path.join(OUTPUT_DIR, "diagrams")
os.makedirs(DIAGRAM_DIR, exist_ok=True)

BRAND_PRIMARY = "#8B2860"
BRAND_SECONDARY = "#B87333"
BOX_FILL = "#FAE8E0"
ARROW_COLOR = "#8B2860"
TEXT_COLOR = "#3C2415"

# ============================================================
# DIAGRAM FUNCTIONS
# ============================================================
def draw_flowchart(steps, title, filename, y_start=8, box_h=0.8, box_w=2.8):
    n = len(steps)
    fig_h = max(3, n * 1.5 + 2)
    fig, ax = plt.subplots(1, 1, figsize=(7, fig_h))
    ax.set_xlim(0, 7)
    ax.set_ylim(0, fig_h)
    ax.axis('off')
    ax.set_facecolor('white')
    fig.patch.set_facecolor('white')
    ax.text(3.5, fig_h - 0.3, title, fontsize=14, fontweight='bold',
            ha='center', va='top', color=BRAND_PRIMARY, fontfamily='serif')
    start_y = fig_h - 1.5
    spacing = min(1.2, (fig_h - 2) / n)
    for i, step in enumerate(steps):
        y = start_y - i * spacing
        color = step.get('color', BOX_FILL)
        border_color = step.get('border', BRAND_PRIMARY)
        text = step['text']
        subtext = step.get('subtext', '')
        box = FancyBboxPatch(
            (3.5 - box_w / 2, y - box_h / 2),
            box_w, box_h,
            boxstyle="round,pad=0.1",
            facecolor=color, edgecolor=border_color, linewidth=1.5, zorder=3
        )
        ax.add_patch(box)
        circle = plt.Circle((3.5 - box_w / 2 - 0.25, y), 0.2,
                            facecolor=BRAND_PRIMARY, edgecolor='white',
                            linewidth=1.5, zorder=4)
        ax.add_patch(circle)
        ax.text(3.5 - box_w / 2 - 0.25, y, str(i + 1),
                fontsize=8, fontweight='bold', ha='center', va='center',
                color='white', zorder=5)
        ax.text(3.5, y + 0.05, text, fontsize=10, fontweight='bold',
                ha='center', va='center', color=TEXT_COLOR, zorder=5)
        if subtext:
            ax.text(3.5, y - 0.25, subtext, fontsize=7,
                    ha='center', va='center', color='#666666',
                    style='italic', zorder=5)
        if i < n - 1:
            next_y = y - spacing
            ax.annotate('', xy=(3.5, next_y + box_h / 2), xytext=(3.5, y - box_h / 2),
                        arrowprops=dict(arrowstyle='->', color=ARROW_COLOR,
                                        lw=1.8, shrinkA=0, shrinkB=0))
    plt.tight_layout(pad=0.5)
    filepath = os.path.join(DIAGRAM_DIR, filename)
    plt.savefig(filepath, dpi=200, bbox_inches='tight', facecolor='white')
    plt.close()
    return filepath


def draw_decision_flowchart(title, filename):
    fig, ax = plt.subplots(1, 1, figsize=(7, 6.5))
    ax.set_xlim(0, 7)
    ax.set_ylim(0, 6.5)
    ax.axis('off')
    ax.set_facecolor('white')
    fig.patch.set_facecolor('white')
    ax.text(3.5, 6.2, title, fontsize=14, fontweight='bold',
            ha='center', va='top', color=BRAND_PRIMARY, fontfamily='serif')

    def box(x, y, w, h, text, sub='', color=BOX_FILL, border=BRAND_PRIMARY):
        b = FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                           boxstyle="round,pad=0.08",
                           facecolor=color, edgecolor=border, linewidth=1.5, zorder=3)
        ax.add_patch(b)
        ax.text(x, y + 0.05, text, fontsize=9, fontweight='bold',
                ha='center', va='center', color=TEXT_COLOR, zorder=5)
        if sub:
            ax.text(x, y - 0.2, sub, fontsize=6.5, ha='center',
                    va='center', color='#666666', style='italic', zorder=5)

    def diamond(x, y, text, color='#FFF3CD', border='#CC9900'):
        d = mpatches.Polygon(
            [[x, y + 0.45], [x + 0.45, y], [x, y - 0.45], [x - 0.45, y]],
            closed=True, facecolor=color, edgecolor=border, linewidth=1.5, zorder=3
        )
        ax.add_patch(d)
        ax.text(x, y, text, fontsize=7.5, fontweight='bold',
                ha='center', va='center', color='#5C3A00', zorder=5)

    def arrow(x1, y1, x2, y2, label=''):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='->', color=ARROW_COLOR,
                                    lw=1.5, shrinkA=0, shrinkB=0))
        if label:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            ax.text(mx + 0.12, my + 0.08, label, fontsize=6.5,
                    color=BRAND_PRIMARY, fontweight='bold', ha='center', va='center',
                    bbox=dict(boxstyle="round,pad=0.05", facecolor='white', edgecolor='none', alpha=0.8))

    box(3.5, 5.3, 2.6, 0.6, "User taps Contact Button", "Call / SMS / WhatsApp")
    arrow(3.5, 5.0, 3.5, 4.3)
    diamond(3.5, 3.9, "Phone number\navailable?")
    arrow(3.5, 3.45, 3.5, 2.8, "Yes")
    arrow(2.8, 3.9, 2.0, 3.9, "No")
    box(2.0, 3.9, 1.2, 0.4, "Show Toast\n'No phone'", color='#F8D7DA', border='#DC3545')
    action_y = 2.2
    box(1.2, action_y, 1.6, 0.55, "Open Dialer", "ACTION_DIAL", BOX_FILL, BRAND_SECONDARY)
    box(3.5, action_y, 1.6, 0.55, "Open WhatsApp", "WhatsApp Intent", BOX_FILL, BRAND_SECONDARY)
    box(5.8, action_y, 1.6, 0.55, "Open SMS", "ACTION_SENDTO", BOX_FILL, BRAND_SECONDARY)
    arrow(3.5, 2.8, 1.2, 2.47)
    arrow(3.5, 2.8, 3.5, 2.47)
    arrow(3.5, 2.8, 5.8, 2.47)
    arrow(1.2, 1.92, 1.2, 1.3)
    arrow(3.5, 1.92, 3.5, 1.3)
    arrow(5.8, 1.92, 5.8, 1.3)
    box(1.2, 0.8, 1.6, 0.5, "Dialer Opens", "with number pre-filled", '#E8F5E9', '#2E7D32')
    box(3.5, 0.8, 1.6, 0.5, "WhatsApp Opens", "with saree message", '#E8F5E9', '#2E7D32')
    box(5.8, 0.8, 1.6, 0.5, "SMS App Opens", "with saree details", '#E8F5E9', '#2E7D32')
    plt.tight_layout(pad=0.5)
    filepath = os.path.join(DIAGRAM_DIR, filename)
    plt.savefig(filepath, dpi=200, bbox_inches='tight', facecolor='white')
    plt.close()
    return filepath


def draw_architecture_diagram(filename):
    fig, ax = plt.subplots(1, 1, figsize=(7.5, 5.5))
    ax.set_xlim(0, 7.5)
    ax.set_ylim(0, 5.5)
    ax.axis('off')
    ax.set_facecolor('white')
    fig.patch.set_facecolor('white')
    ax.text(3.75, 5.3, "Namma Vastra \u2013 System Architecture", fontsize=14,
            fontweight='bold', ha='center', va='top', color=BRAND_PRIMARY, fontfamily='serif')

    def layer_box(x, y, w, h, color, label, alpha=0.15):
        b = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.12",
                           facecolor=color, edgecolor=color, linewidth=2, alpha=alpha, zorder=1)
        ax.add_patch(b)
        ax.text(x + w / 2, y + h - 0.2, label, fontsize=10, fontweight='bold',
                ha='center', va='top', color=color, zorder=2)

    def comp_box(x, y, w, h, text, color='white', border=BRAND_PRIMARY, fontsize=7):
        b = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06",
                           facecolor=color, edgecolor=border, linewidth=1.2, zorder=3)
        ax.add_patch(b)
        ax.text(x + w / 2, y + h / 2, text, fontsize=fontsize, fontweight='bold',
                ha='center', va='center', color=TEXT_COLOR, zorder=4)

    def conn(x1, y1, x2, y2):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='->', color='#999999', lw=1.2, shrinkA=2, shrinkB=2))

    # Layers
    layer_box(0.2, 0.2, 7.1, 1.4, BRAND_PRIMARY, "PRESENTATION LAYER")
    layer_box(0.2, 1.8, 7.1, 1.8, BRAND_SECONDARY, "DATA LAYER")
    layer_box(0.2, 3.8, 7.1, 1.3, '#6B4C3B', "PLATFORM & UTILITY LAYER", 0.1)

    # Presentation layer
    comp_box(0.4, 0.4, 1.5, 0.7, "MainActivity\nNavHostFragment", '#FFF0E0')
    comp_box(2.1, 0.4, 1.2, 0.7, "TrendBoard\nFragment", '#FFF0E0')
    comp_box(3.5, 0.4, 1.2, 0.7, "LoomGallery\nFragment", '#FFF0E0')
    comp_box(4.9, 0.4, 1.2, 0.7, "PriceCalc\nFragment", '#FFF0E0')
    comp_box(6.3, 0.4, 0.8, 0.7, "WeaverStory\nFragment", '#FFF0E0')
    comp_box(1.5, 1.2, 1.6, 0.5, "LoomAdapter / TrendAdapter", '#FFF0E0')
    comp_box(3.5, 1.2, 1.4, 0.5, "WeaverWhatsApp Util", '#FFF0E0')
    comp_box(5.3, 1.2, 1.8, 0.5, "ViewBinding + Coil", '#FFF0E0')

    # Data layer
    comp_box(0.4, 2.0, 1.6, 0.8, "AppDatabase\n(singleton)", '#FFE8D0', BRAND_SECONDARY)
    comp_box(2.2, 2.0, 1.4, 0.8, "SareeDao\nobserveAll / insert\n/ deleteById", '#FFE8D0', BRAND_SECONDARY)
    comp_box(3.8, 2.0, 1.4, 0.8, "TrendDao\nobserveAll / count\n/ insertAll", '#FFE8D0', BRAND_SECONDARY)
    comp_box(5.4, 2.0, 1.2, 0.8, "TrendSeed\nDefaults", '#FFE8D0', BRAND_SECONDARY)
    comp_box(2.8, 3.0, 1.8, 0.5, "nammavastra_gallery.db", '#F5E0D0', BRAND_SECONDARY, 8)
    comp_box(0.4, 2.0, 1.6, 0.8, "SareeEntity\nTrendEntity", '#FFE8D0', BRAND_SECONDARY, 7)

    # Platform layer
    comp_box(0.4, 4.0, 2.0, 0.7, "Android SDK\nAPI 24 \u2013 34", '#EDE0D8', '#6B4C3B')
    comp_box(2.6, 4.0, 2.0, 0.7, "Room + Flow\n(Reactive DB)", '#EDE0D8', '#6B4C3B')
    comp_box(4.8, 4.0, 2.3, 0.7, "Jetpack Navigation\n+ Material 3", '#EDE0D8', '#6B4C3B')

    # Connections
    conn(1.2, 1.9, 1.2, 1.4)
    conn(2.9, 1.9, 2.9, 1.4)
    conn(4.5, 1.9, 4.5, 1.4)

    plt.tight_layout(pad=0.3)
    filepath = os.path.join(DIAGRAM_DIR, filename)
    plt.savefig(filepath, dpi=200, bbox_inches='tight', facecolor='white')
    plt.close()
    return filepath


# ============================================================
# CREATE DIAGRAMS
# ============================================================
print("Creating diagrams...")

add_saree_steps = [
    {"text": "User taps + FAB button", "subtext": "Floating Action Button"},
    {"text": "Choose input source", "subtext": "Camera or Gallery"},
    {"text": "Capture / Pick Image", "subtext": "CameraX or ActivityResultContract"},
    {"text": "Copy image to internal storage", "subtext": "filesDir/saree_images/"},
    {"text": "Fill saree details", "subtext": "Title, Price, Weaver Phone"},
    {"text": "Save to Room Database", "subtext": "SareeDao.insert()"},
    {"text": "Gallery list auto-updates", "subtext": "Flow<List<SareeEntity>>"},
    {"text": "Saree displayed in RecyclerView", "subtext": "Coil loads image from URI"},
]
diag1 = draw_flowchart(add_saree_steps, "Fig 4.1: Add Saree \u2013 Application Workflow", "diagram_add_saree.png")
diag2 = draw_decision_flowchart("Fig 4.2: Weaver Contact Workflow", "diagram_contact_weaver.png")
diag3 = draw_architecture_diagram("diagram_architecture.png")

print("All diagrams created.")

# ============================================================
# BUILD DOCUMENT
# ============================================================
print("Building .docx report...")

doc = Document()

# Page margins
for section in doc.sections:
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.18)
    section.right_margin = Cm(3.18)

# Default style
style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(12)
style.paragraph_format.line_spacing = 1.5
style.paragraph_format.space_after = Pt(6)

for level in range(1, 4):
    hs = doc.styles[f'Heading {level}']
    hs.font.name = 'Times New Roman'
    hs.font.color.rgb = RGBColor(0x8B, 0x28, 0x60)
    if level == 1:
        hs.font.size = Pt(16)
    elif level == 2:
        hs.font.size = Pt(14)
    else:
        hs.font.size = Pt(12)


def add_para(text, bold=False, italic=False, alignment=None, size=None, space_after=None):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.name = 'Times New Roman'
    if size:
        run.font.size = Pt(size)
    if alignment:
        p.alignment = alignment
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    return p


def add_bullet(text, level=0):
    p = doc.add_paragraph(text, style='List Bullet')
    p.paragraph_format.left_indent = Cm(1.27 + level * 0.63)
    p.paragraph_format.line_spacing = 1.5
    for run in p.runs:
        run.font.name = 'Times New Roman'
    return p


def add_image_centered(path, width=Inches(5.2)):
    if os.path.exists(path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(path, width=width)


# ============================================================
# COVER PAGE
# ============================================================
for _ in range(5):
    doc.add_paragraph()

add_para("ANDROID APP DEVELOPMENT USING GENERATIVE AI", bold=True, size=18,
         alignment=WD_ALIGN_PARAGRAPH.CENTER)
doc.add_paragraph()
add_para("INTERNSHIP REPORT", bold=True, size=16,
         alignment=WD_ALIGN_PARAGRAPH.CENTER)
add_para("on", size=12, alignment=WD_ALIGN_PARAGRAPH.CENTER)
add_para("Namma Vastra \u2013 Handloom Saree Cataloging and", bold=True, size=14,
         alignment=WD_ALIGN_PARAGRAPH.CENTER)
add_para("Weaver Connectivity Platform", bold=True, size=14,
         alignment=WD_ALIGN_PARAGRAPH.CENTER)

doc.add_paragraph()
doc.add_paragraph()

add_para("Submitted in partial fulfillment for the award of the degree of", size=12,
         alignment=WD_ALIGN_PARAGRAPH.CENTER)
add_para("Bachelor of Engineering", bold=True, size=13,
         alignment=WD_ALIGN_PARAGRAPH.CENTER)
add_para("in", size=12, alignment=WD_ALIGN_PARAGRAPH.CENTER)
add_para("Information Science and Engineering", bold=True, size=13,
         alignment=WD_ALIGN_PARAGRAPH.CENTER)

doc.add_paragraph()
doc.add_paragraph()

add_para("Submitted by", size=12, alignment=WD_ALIGN_PARAGRAPH.CENTER)
add_para("[Student Name]", bold=True, size=13, alignment=WD_ALIGN_PARAGRAPH.CENTER)
add_para("[USN]", size=12, alignment=WD_ALIGN_PARAGRAPH.CENTER)

doc.add_paragraph()

add_para("Under the guidance of", size=12, alignment=WD_ALIGN_PARAGRAPH.CENTER)
add_para("[Guide Name]", bold=True, size=13, alignment=WD_ALIGN_PARAGRAPH.CENTER)

doc.add_paragraph()
doc.add_paragraph()

add_para("Department of Information Science and Engineering", bold=True, size=12,
         alignment=WD_ALIGN_PARAGRAPH.CENTER)
add_para("JSS Academy of Technical Education, Bangalore", bold=True, size=12,
         alignment=WD_ALIGN_PARAGRAPH.CENTER)
add_para("[Month Year]", size=12, alignment=WD_ALIGN_PARAGRAPH.CENTER)

doc.add_page_break()

# ============================================================
# CONTENTS PAGE (placeholder TOC)
# ============================================================
doc.add_heading('Contents', level=1)

# Simulated TOC
toc_entries = [
    ("1", "Introduction", "1"),
    ("  1.1", "Role of Generative AI in Android Development", "1"),
    ("  1.2", "About the Internship", "2"),
    ("  1.3", "About this Report", "2"),
    ("2", "About the Organisation", "3"),
    ("  2.1", "Overview of MindMatrix", "3"),
    ("  2.2", "Vision", "3"),
    ("  2.3", "Mission", "4"),
    ("  2.4", "Services Offered", "4"),
    ("    2.4.1", "Android App Development using Generative AI", "4"),
    ("    2.4.2", "Generative AI and Prompt Engineering", "4"),
    ("    2.4.3", "Web and Cloud Development", "5"),
    ("    2.4.4", "UI/UX Design and Prototyping", "5"),
    ("    2.4.5", "Machine Learning and Data Science", "5"),
    ("  2.5", "Internship Programme Structure", "5"),
    ("3", "Internship Objective", "7"),
    ("  3.1", "Overview", "7"),
    ("  3.2", "Problem Statement", "7"),
    ("  3.3", "Project Vision", "7"),
    ("  3.4", "Core Objectives", "8"),
    ("  3.5", "Technology Stack", "9"),
    ("  3.6", "Impact Goals", "11"),
    ("4", "Learning Experiences", "12"),
    ("  4.1", "Learning Phase \u2013 Kotlin and Android Foundations", "12"),
    ("  4.2", "Project 1 \u2013 Quiz App", "12"),
    ("    4.2.1", "Overview", "12"),
    ("    4.2.2", "What Was Learnt", "13"),
    ("  4.3", "Project 2 \u2013 Krushi Jodi (Side Project)", "13"),
    ("    4.3.1", "Overview", "13"),
    ("    4.3.2", "What Was Learnt", "14"),
    ("  4.4", "Project 3 \u2013 Namma Vastra (Main Project)", "15"),
    ("    4.4.1", "Overview", "15"),
    ("    4.4.2", "App Flow and Navigation", "15"),
    ("    4.4.3", "System Architecture", "16"),
    ("    4.4.4", "Data Flow", "18"),
    ("    4.4.5", "Application Workflow", "19"),
    ("    4.4.6", "MVVM Architecture", "20"),
    ("    4.4.7", "Room Database Integration", "20"),
    ("    4.4.8", "Gemini AI Integration Concepts", "22"),
    ("    4.4.9", "Challenges Faced", "22"),
    ("5", "Learning Outcomes", "24"),
    ("  5.1", "Technical Outcomes", "24"),
    ("  5.2", "Design and Product Outcomes", "25"),
    ("  5.3", "Professional Outcomes", "25"),
    ("6", "Conclusion", "27"),
    ("  6.1", "Summary", "27"),
    ("  6.2", "What Was Built and Delivered", "27"),
    ("  6.3", "What Makes This Project Stand Out", "28"),
    ("  6.4", "Key Takeaways", "28"),
]

for num, title, page in toc_entries:
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run(f"{num}  {title}")
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    # page number right-aligned
    run2 = p.add_run(f"  {page}")
    run2.font.name = 'Times New Roman'
    run2.font.size = Pt(12)

doc.add_page_break()

# ============================================================
# 1. INTRODUCTION
# ============================================================
doc.add_heading('1  Introduction', level=1)

doc.add_heading('1.1  Role of Generative AI in Android Development', level=2)
doc.add_paragraph(
    "Generative Artificial Intelligence has emerged as a transformative force in software development, "
    "particularly in mobile application development. Tools such as GitHub Copilot, ChatGPT, and Gemini "
    "have revolutionized the way developers write code, design user interfaces, and debug applications. "
    "In the context of Android development, generative AI assists developers by suggesting code snippets, "
    "generating boilerplate code for Room entities and DAOs, creating XML layouts, and even proposing "
    "architectural patterns tailored to specific project requirements."
)
doc.add_paragraph(
    "During the development of Namma Vastra, generative AI tools were leveraged to accelerate various "
    "aspects of the development lifecycle. AI-assisted code generation was employed to create Room "
    "database entities and Data Access Objects, reducing manual coding effort and minimizing syntax errors. "
    "AI tools also aided in debugging by analyzing crash logs and suggesting fixes, optimizing Kotlin "
    "coroutine implementations for efficient database operations, and generating documentation comments "
    "for complex business logic. This symbiotic relationship between the developer and AI tools not only "
    "shortened the development cycle but also exposed the intern to modern AI-assisted development workflows "
    "that are becoming industry standard."
)

doc.add_heading('1.2  About the Internship', level=2)
doc.add_paragraph(
    "This internship was undertaken at MindMatrix, a technology solutions company specializing in "
    "AI-integrated software development. The internship spanned a duration of [X] weeks/months, during "
    "which the intern worked on Android application development using Kotlin, Jetpack libraries, and "
    "generative AI tools. The primary objective of the internship was to gain hands-on experience in "
    "building production-quality Android applications while leveraging AI-assisted development methodologies."
)
doc.add_paragraph(
    "The intern was assigned to the mobile development team and was responsible for designing, "
    "implementing, and testing the Namma Vastra application. Throughout the internship, the intern "
    "worked with modern Android development frameworks including Room database for local persistence, "
    "Jetpack Navigation Component for screen transitions, Coil for image loading, and Material Design 3 "
    "for user interface components. The internship provided exposure to the complete software development "
    "lifecycle, from requirement analysis and architectural design to implementation, testing, and "
    "documentation."
)

doc.add_heading('1.3  About this Report', level=2)
doc.add_paragraph(
    "This report documents the work undertaken during the internship at MindMatrix, focusing on the "
    "development of the Namma Vastra Android application. The report is structured into six chapters. "
    "Chapter 1 provides an introduction to the internship and the role of generative AI in Android "
    "development. Chapter 2 describes the host organisation, its vision, mission, and service offerings. "
    "Chapter 3 outlines the internship objectives, including the problem statement, project vision, and "
    "technology stack. Chapter 4 details the learning experiences gained through various projects, with "
    "particular emphasis on the Namma Vastra application. Chapter 5 presents the learning outcomes across "
    "technical, design, and professional dimensions. Chapter 6 concludes the report with a summary of "
    "achievements and key takeaways."
)

doc.add_page_break()

# ============================================================
# 2. ABOUT THE ORGANISATION
# ============================================================
doc.add_heading('2  About the Organisation', level=1)

doc.add_heading('2.1  Overview of MindMatrix', level=2)
doc.add_paragraph(
    "MindMatrix is a forward-thinking technology solutions company dedicated to bridging the gap between "
    "artificial intelligence and practical software development. Founded with the vision of making AI "
    "accessible to every developer, MindMatrix specializes in creating intelligent, scalable, and "
    "user-centric digital solutions across mobile, web, and cloud platforms. The company operates at "
    "the intersection of cutting-edge AI research and real-world application development, providing "
    "services that range from AI-assisted Android development to full-stack cloud solutions."
)
doc.add_paragraph(
    "MindMatrix fosters a culture of continuous learning and innovation, encouraging interns and "
    "employees to experiment with emerging technologies while maintaining a strong focus on software "
    "quality and user experience. The organisation's collaborative environment and mentorship-driven "
    "approach make it an ideal setting for aspiring developers to build practical skills and gain "
    "industry exposure."
)

doc.add_heading('2.2  Vision', level=2)
doc.add_paragraph(
    "To empower every developer with the tools and knowledge of generative AI, enabling the creation "
    "of intelligent, efficient, and impactful software solutions that address real-world challenges."
)

doc.add_heading('2.3  Mission', level=2)
doc.add_paragraph(
    "MindMatrix is committed to:\n\n"
    "\u2022  Providing comprehensive training in AI-assisted software development methodologies.\n"
    "\u2022  Delivering high-quality, production-ready applications that leverage the latest technological "
    "advancements.\n"
    "\u2022  Cultivating a learning ecosystem where interns and professionals can develop both technical "
    "expertise and professional competencies.\n"
    "\u2022  Promoting the integration of generative AI tools into mainstream development workflows to "
    "enhance productivity and code quality.\n"
    "\u2022  Contributing to the broader developer community through knowledge sharing and open-source "
    "initiatives."
)

doc.add_heading('2.4  Services Offered', level=2)

doc.add_heading('2.4.1  Android App Development using Generative AI', level=3)
doc.add_paragraph(
    "MindMatrix specializes in developing Android applications using Kotlin and Jetpack libraries, "
    "with AI-assisted coding techniques to accelerate development. The team leverages generative AI "
    "tools for code generation, debugging, UI prototyping, and performance optimization, delivering "
    "robust and feature-rich mobile applications."
)

doc.add_heading('2.4.2  Generative AI and Prompt Engineering', level=3)
doc.add_paragraph(
    "The organisation offers expertise in prompt engineering and generative AI model fine-tuning, "
    "enabling clients to harness the power of large language models for custom use cases including "
    "code generation, content creation, data analysis, and automated documentation."
)

doc.add_heading('2.4.3  Web and Cloud Development', level=3)
doc.add_paragraph(
    "MindMatrix provides full-stack web development services using modern frameworks along with "
    "cloud infrastructure setup and management on platforms such as AWS, Google Cloud, and Azure, "
    "ensuring scalable and reliable deployment of applications."
)

doc.add_heading('2.4.4  UI/UX Design and Prototyping', level=3)
doc.add_paragraph(
    "The company offers end-to-end UI/UX design services, from user research and wireframing to "
    "high-fidelity prototyping and usability testing, with a focus on creating intuitive and "
    "accessible user experiences aligned with Material Design guidelines."
)

doc.add_heading('2.4.5  Machine Learning and Data Science', level=3)
doc.add_paragraph(
    "MindMatrix's capabilities extend to machine learning model development, data pipeline "
    "engineering, and AI-powered analytics, enabling clients to derive actionable insights from "
    "their data and build intelligent applications."
)

doc.add_heading('2.5  Internship Programme Structure', level=2)
doc.add_paragraph(
    "The internship programme at MindMatrix is structured to provide a progressive learning "
    "experience. Interns begin with a foundational learning phase covering Kotlin programming, "
    "Android development fundamentals, and generative AI tool familiarization. This is followed "
    "by hands-on project work where interns apply their learning to build real-world applications "
    "under the guidance of experienced mentors."
)
doc.add_paragraph(
    "The programme emphasizes practical skill development through project-based learning. Each intern "
    "works on multiple projects of increasing complexity, starting with simple applications to build "
    "confidence and culminating in a major project that demonstrates comprehensive understanding of "
    "Android development concepts. Regular code reviews, stand-up meetings, and knowledge-sharing "
    "sessions ensure continuous feedback and collaborative learning."
)

doc.add_page_break()

# ============================================================
# 3. INTERNSHIP OBJECTIVE
# ============================================================
doc.add_heading('3  Internship Objective', level=1)

doc.add_heading('3.1  Overview', level=2)
doc.add_paragraph(
    "The primary objective of this internship was to gain practical experience in Android application "
    "development using modern development frameworks and AI-assisted tools, culminating in the creation "
    "of a meaningful, production-quality application that addresses a real-world need. The intern was "
    "tasked with building Namma Vastra, a mobile platform for handloom saree cataloging and weaver "
    "connectivity, from concept to deployment-ready state."
)

doc.add_heading('3.2  Problem Statement', level=2)
doc.add_paragraph(
    "Handloom weavers in India, particularly those specializing in traditional Ilkal sarees, face "
    "significant challenges in the modern marketplace. These challenges include the lack of digital "
    "tools for product cataloging, reliance on intermediaries for buyer communication, absence of "
    "standardized pricing mechanisms, limited exposure to market trends, and poor accessibility of "
    "technology in remote areas. Existing solutions are either too complex for weavers with limited "
    "technical literacy or require constant internet connectivity, which is often unavailable in rural "
    "weaving communities. There is a pressing need for a simple, offline-capable mobile application "
    "that empowers weavers to catalog their products, connect directly with buyers, calculate fair "
    "prices, and stay informed about popular design trends."
)

doc.add_heading('3.3  Project Vision', level=2)
doc.add_paragraph(
    "The vision for Namma Vastra is to create an inclusive digital ecosystem that bridges the gap "
    "between traditional handloom craftsmanship and modern technology. The application aims to empower "
    "weavers by providing them with the digital tools necessary to showcase their work, communicate "
    "directly with buyers, determine fair prices for their products, and draw inspiration from "
    "prevailing market trends. By operating primarily on-device with no mandatory internet requirement, "
    "Namma Vastra strives to be accessible to weavers in the most remote areas, thereby contributing "
    "to the preservation and promotion of India's rich handloom heritage."
)

doc.add_heading('3.4  Core Objectives', level=2)
doc.add_paragraph("The following core objectives were established for the Namma Vastra project:")

objectives = [
    "To design and develop an intuitive Android application for cataloging handloom sarees with photographic documentation and metadata storage using Room database.",
    "To implement a robust weaver contact system supporting phone calls, SMS, and WhatsApp communication through Android's implicit intent system.",
    "To create a fair price calculator that computes equitable retail prices based on material costs and labor hours using a transparent pricing formula.",
    "To build a trend board feature that showcases popular design patterns with images loaded via Coil and facilitates designer inquiries through WhatsApp integration.",
    "To incorporate educational content about Ilkal sarees and traditional weaving heritage to promote cultural awareness.",
    "To ensure the application is fully functional offline with all core features accessible without internet connectivity.",
    "To implement Material Design 3 principles with custom brand theming for an intuitive and visually appealing user experience.",
    "To leverage generative AI tools throughout the development process to accelerate coding, debugging, and documentation.",
]
for obj in objectives:
    add_bullet(obj)

doc.add_heading('3.5  Technology Stack', level=2)
doc.add_paragraph(
    "The Namma Vastra application was built using the following technologies and libraries:"
)

table = doc.add_table(rows=11, cols=3)
table.style = 'Light Grid Accent 1'
table.alignment = WD_TABLE_ALIGNMENT.CENTER

headers = ['Technology / Library', 'Version', 'Purpose']
tech_data = [
    ('Kotlin', '1.9.22', 'Primary programming language for Android development'),
    ('Android Gradle Plugin', '8.2.2', 'Build system and project configuration'),
    ('Minimum SDK / Target SDK', '24 / 34', 'Android 7.0 (Nougat) to Android 14'),
    ('Jetpack Navigation', '2.7.6', 'Fragment-based navigation with bottom navigation'),
    ('Room Database', '2.6.1', 'Local persistence with reactive Flow queries'),
    ('Coil', '2.5.0', 'Lightweight Kotlin-first image loading library'),
    ('Material Design 3', '1.11.0', 'Modern UI component library (Material You)'),
    ('Lifecycle Runtime KTX', '2.7.0', 'Lifecycle-aware coroutine scopes for fragments'),
    ('ConstraintLayout', '2.1.4', 'Flexible and responsive layout system'),
    ('Generative AI Tools', '\u2014', 'GitHub Copilot, ChatGPT, Gemini for code assistance'),
]

for i, h in enumerate(headers):
    for p in table.rows[0].cells[i].paragraphs:
        p.text = ''
        run = p.add_run(h)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(10)

for ri, (tech, ver, purpose) in enumerate(tech_data, 1):
    for ci, val in enumerate([tech, ver, purpose]):
        p = table.rows[ri].cells[ci].paragraphs[0]
        p.text = ''
        run = p.add_run(val)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(10)

doc.add_paragraph()

doc.add_heading('3.6  Impact Goals', level=2)
doc.add_paragraph(
    "Beyond technical objectives, the Namma Vastra project aims to create meaningful social impact:"
)
impact_goals = [
    "Economic Empowerment: Providing weavers with direct access to buyers, eliminating intermediary commissions, and enabling fair pricing for their products.",
    "Preservation of Heritage: Promoting awareness and appreciation of traditional Ilkal sarees and handloom weaving techniques among younger generations.",
    "Digital Inclusion: Ensuring accessibility for weavers in remote areas through offline-first architecture and simple, intuitive user interfaces.",
    "Market Connectivity: Bridging the information gap between weavers and market trends, enabling data-driven design and production decisions.",
    "Community Building: Facilitating direct communication channels between weavers and buyers, fostering relationships built on transparency and trust."
]
for ig in impact_goals:
    add_bullet(ig)

doc.add_page_break()

# ============================================================
# 4. LEARNING EXPERIENCES
# ============================================================
doc.add_heading('4  Learning Experiences', level=1)

doc.add_heading('4.1  Learning Phase \u2013 Kotlin and Android Foundations', level=2)
doc.add_paragraph(
    "The internship began with an intensive learning phase focused on building a strong foundation in "
    "Kotlin programming and Android development. This phase covered Kotlin fundamentals including "
    "null safety, extension functions, coroutines, and flow, followed by Android-specific concepts "
    "such as Activity and Fragment lifecycle, RecyclerView patterns, ViewBinding, and intent system. "
    "The intern also received training on generative AI tools and their integration into the development "
    "workflow, learning how to effectively use AI assistants for code generation, debugging, and "
    "documentation. This foundational phase was crucial in preparing the intern for the project work "
    "that followed, ensuring familiarity with both the language features and the development environment."
)

doc.add_heading('4.2  Project 1 \u2013 Quiz App', level=2)

doc.add_heading('4.2.1  Overview', level=3)
doc.add_paragraph(
    "The first project undertaken during the internship was a simple Quiz Application. This project "
    "served as a practical exercise to reinforce the concepts learned during the foundational phase. "
    "The app presented users with multiple-choice questions on general knowledge topics, tracked "
    "scores, and displayed results at the end of the quiz. The application featured a clean, "
    "single-screen interface with question cards, progress indication, and animated transitions "
    "between questions."
)

doc.add_heading('4.2.2  What Was Learnt', level=3)
doc.add_paragraph(
    "Developing the Quiz App provided hands-on experience with several core Android concepts: "
    "Activity and Fragment lifecycle management, RecyclerView with custom adapters for question "
    "lists, shared preferences for high-score persistence, and explicit intents for screen navigation. "
    "The project also introduced the intern to Material Design component styling, constraint layout "
    "best practices, and basic state management patterns. This project built confidence in "
    "implementing complete, functional Android screens with proper user interaction handling."
)

doc.add_heading('4.3  Project 2 \u2013 Krushi Jodi (Side Project)', level=2)

doc.add_heading('4.3.1  Overview', level=3)
doc.add_paragraph(
    "Krushi Jodi was a side project developed alongside the main internship work. The application "
    "was designed as an agricultural connectivity platform aimed at helping farmers find and connect "
    "with agricultural service providers, equipment owners, and fellow farmers in their region. "
    "The project explored concepts of user profiles, service listing, and basic matchmaking "
    "functionality between farmers and service providers."
)

doc.add_heading('4.3.2  What Was Learnt', level=3)
doc.add_paragraph(
    "Krushi Jodi provided exposure to more complex Android development patterns including multi-screen "
    "navigation using Jetpack Navigation Component, form handling with input validation, and "
    "data persistence using Room database. The project introduced the intern to the MVVM architectural "
    "pattern with ViewModel classes, LiveData for reactive UI updates, and the repository pattern "
    "for data layer abstraction. The intern also gained experience with user profile management, "
    "image handling from device storage, and implementing search and filter functionality. This project "
    "significantly deepened the intern's understanding of Android architecture best practices and "
    "prepared them for the complexity of the main project."
)

doc.add_heading('4.4  Project 3 \u2013 Namma Vastra (Main Project)', level=2)

doc.add_heading('4.4.1  Overview', level=3)
doc.add_paragraph(
    "Namma Vastra (Kannada for \"Our Cloth\") is the capstone project of the internship and represents "
    "the primary deliverable. The application is a comprehensive Android platform designed to support "
    "Indian handloom saree weavers by providing digital tools for product cataloging, buyer communication, "
    "fair price calculation, trend awareness, and cultural education. The app was built using Kotlin "
    "with modern Android development practices including Room database for local persistence, Jetpack "
    "Navigation for screen management, Coil for image loading, and Material Design 3 for the user "
    "interface. The application operates entirely on-device, ensuring accessibility in areas with "
    "limited internet connectivity."
)

doc.add_heading('4.4.2  App Flow and Navigation', level=3)
doc.add_paragraph(
    "Namma Vastra follows a single-activity architecture with four main screens managed by the "
    "Jetpack Navigation Component. The bottom navigation bar provides access to all sections:"
)
nav_items = [
    "Trend Board (Home): Displays popular design trends in a 2-column grid. Features automatic seeding of default trends on first launch and WhatsApp-based designer inquiries.",
    "Handloom Gallery: Core CRUD interface for cataloging sarees. Supports camera capture and gallery import, metadata entry, image storage, and contact actions.",
    "Fair Price Calculator: Input-driven tool that computes retail prices using the formula (material cost + labor hours \u00d7 150) \u00d7 1.20.",
    "Weaver's Story: Educational screen presenting the history and cultural significance of Ilkal sarees and handloom weaving traditions."
]
for item in nav_items:
    add_bullet(item)

doc.add_paragraph(
    "Navigation between screens is managed through the NavHostFragment, with the NavigationUI "
    "class binding the BottomNavigationView to the navigation controller. The TrendBoardFragment "
    "serves as the start destination, greeting users with trending designs upon launch."
)

add_image_centered(os.path.join(DIAGRAM_DIR, "diagram_add_saree.png"), Inches(4.5))

doc.add_heading('4.4.3  System Architecture', level=3)
doc.add_paragraph(
    "Namma Vastra employs a simplified MVVM (Model-View-ViewModel) architectural pattern adapted "
    "for small-scale applications. The architecture is organized into three primary layers:"
)
arch_items = [
    "Presentation Layer: Consists of a single MainActivity hosting a NavHostFragment with four fragment destinations. Each fragment manages its own UI logic and observes data from the Room database using lifecycleScope and repeatOnLifecycle. ViewBinding provides type-safe access to UI components.",
    "Data Layer: Built on Room database with two entities (SareeEntity and TrendEntity) and corresponding DAOs. The DAOs return Kotlin Flow objects for reactive observation. The AppDatabase is implemented as a thread-safe singleton.",
    "Utility Layer: Contains the WeaverWhatsApp utility class that encapsulates all weaver contact logic, including dialer (ACTION_DIAL), SMS (ACTION_SENDTO), and WhatsApp (com.whatsapp / com.whatsapp.w4b) intent handling."
]
for item in arch_items:
    add_bullet(item)

add_image_centered(diag3, Inches(5.0))

doc.add_heading('4.4.4  Data Flow', level=3)
doc.add_paragraph(
    "Data flows unidirectionally through the application, following reactive patterns enabled by "
    "Room's Flow API. When a user adds a new saree, the captured image is first copied to the "
    "application's internal storage directory (filesDir/saree_images/) for reliable offline access. "
    "The saree metadata, including the local image URI, is then inserted into the Room database via "
    "SareeDao.insert(). The DAO returns the auto-generated row ID, and the reactive Flow in the "
    "fragment automatically triggers a RecyclerView update, displaying the new saree without "
    "manual refresh. This reactive pattern ensures the UI always reflects the current database state."
)
doc.add_paragraph(
    "For trend data, on first launch the application checks if trend records exist in the database "
    "using trendDao.count(). If the database is empty, it seeds four preset trend items (Pastel Grey, "
    "Royal Blue, Mint Green, Peach Gold) with Unsplash image URLs. The fragment then observes "
    "trendDao.observeAll() as a Flow and renders the trends in a 2-column grid layout using "
    "RecyclerView with GridLayoutManager."
)

doc.add_heading('4.4.5  Application Workflow', level=3)
doc.add_paragraph(
    "The core workflow for adding and managing sarees involves the following steps:"
)
workflow_steps = [
    "User taps the Floating Action Button (FAB) on the gallery screen.",
    "A choice is presented between camera capture and gallery selection.",
    "If camera is selected, camera permission is requested (if not already granted) and the camera app is launched via TakePicture contract with a FileProvider URI.",
    "If gallery is selected, the system photo picker is opened via GetContent contract.",
    "The captured/selected image is copied to the application's internal storage (filesDir/saree_images/) with a unique filename.",
    "An add-saree dialog appears prompting the user to enter the saree title, price in Rupees, and weaver's phone number.",
    "On confirmation, the saree data is inserted into the Room database via SareeDao.insert().",
    "The RecyclerView adapter automatically updates via the observed Flow, displaying the new saree card with image, title, and price.",
    "Users can delete sarees via a confirmation dialog, which also removes the associated image file from internal storage."
]
for i, ws in enumerate(workflow_steps, 1):
    add_bullet(f"Step {i}: {ws}")

doc.add_paragraph()
doc.add_paragraph(
    "The weaver contact workflow allows users to initiate communication through three channels:"
)
contact_steps = [
    "Call: Opens the phone dialer with the weaver's number pre-filled using ACTION_DIAL intent (no automatic dialing, preserving user privacy).",
    "WhatsApp: Launches WhatsApp (personal or business) with a pre-filled message containing the saree title, price, and inquiry text.",
    "SMS: Opens the default SMS app with the weaver's number and a pre-composed message about the saree."
]
for cs in contact_steps:
    add_bullet(cs)

add_image_centered(diag2, Inches(5.2))

doc.add_heading('4.4.6  MVVM Architecture', level=3)
doc.add_paragraph(
    "While Namma Vastra does not use explicit ViewModel classes (androidx.lifecycle.ViewModel), it "
    "achieves effective separation of concerns through its architectural design. Fragments serve as "
    "the View layer, directly observing Room DAO Flow objects using lifecycleScope.launch combined "
    "with repeatOnLifecycle(Lifecycle.State.STARTED). This approach ensures that database observations "
    "are automatically started and stopped in accordance with the fragment's lifecycle, preventing "
    "memory leaks and unnecessary database access. The AppDatabase singleton serves as the data layer, "
    "with DAOs providing reactive data streams. This simplified MVVM-lite approach is well-suited for "
    "the application's scope while maintaining clean architecture principles."
)

doc.add_heading('4.4.7  Room Database Integration', level=3)
doc.add_paragraph(
    "The Room database (nammavastra_gallery.db, version 2) contains two entities:"
)
db_items = [
    "SareeEntity: Stores saree records with fields for id (auto-generated primary key), title, price, image_path (local file path or URL), weaverPhone (nullable), and createdAt (timestamp).",
    "TrendEntity: Stores trend records with fields for id (manual primary key), title, and imageUrl."
]
for db in db_items:
    add_bullet(db)

doc.add_paragraph(
    "The database migration from version 1 to version 2 added the trends table while preserving "
    "existing saree data. A fallbackToDestructiveMigration() strategy is configured as a safety "
    "measure for unplanned schema changes during development. The SareeDao provides observeAll() "
    "(returning Flow ordered by createdAt DESC), insert(), and deleteById() operations. The TrendDao "
    "provides observeAll(), count(), and insertAll() with IGNORE conflict strategy to prevent "
    "duplicate seeding."
)

doc.add_heading('4.4.8  Gemini AI Integration Concepts', level=3)
doc.add_paragraph(
    "The internship also explored the potential integration of Google's Gemini AI into Android "
    "applications. The intern studied the Gemini API documentation and understood how large language "
    "models could enhance applications through features such as intelligent search across cataloged "
    "sarees, automated description generation from saree images, conversational interfaces for "
    "pricing guidance, and trend analysis and recommendations. While the current version of Namma "
    "Vastra does not implement Gemini AI integration, the exploration provided valuable insights into "
    "the capabilities and implementation patterns of AI-powered mobile features, laying the groundwork "
    "for future enhancements."
)

doc.add_heading('4.4.9  Challenges Faced', level=3)
doc.add_paragraph(
    "Several challenges were encountered during the development of Namma Vastra:"
)
challenges = [
    "Camera Integration: Implementing reliable camera capture across different Android versions required careful handling of FileProvider URIs, camera permission flows, and temporary file management. The TakePicture contract approach required understanding of ActivityResultContracts and proper URI authorization.",
    "Image Storage Management: Managing image files in internal storage while maintaining database consistency required implementing a clean file naming strategy and ensuring that delete operations properly clean up both database records and associated image files.",
    "Offline-First Design: Ensuring all core features function without internet connectivity required careful architecture decisions, particularly for image handling (local storage copies) and trend data (pre-seeded defaults with fallback options).",
    "WhatsApp Integration: Implementing reliable WhatsApp intent handling required understanding of Android's package manager query capabilities, fallback mechanisms for WhatsApp Business, and proper URI encoding for message text.",
    "UI Consistency: Maintaining visual consistency across all screens while implementing Material Design 3 theming required careful management of color resources, typography, and component styling across both light and dark themes.",
    "Learning Curve: Adapting to Kotlin coroutines and Flow API for reactive database operations required significant learning effort, particularly understanding the differences between LiveData and Flow and proper lifecycle management."
]
for ch in challenges:
    add_bullet(ch)

doc.add_page_break()

# ============================================================
# 5. LEARNING OUTCOMES
# ============================================================
doc.add_heading('5  Learning Outcomes', level=1)

doc.add_heading('5.1  Technical Outcomes', level=2)
doc.add_paragraph(
    "The internship resulted in significant technical skill development across multiple dimensions "
    "of Android development:"
)
tech_outcomes = [
    "Kotlin Proficiency: Gained strong command over Kotlin including coroutines, Flow, extension functions, sealed classes, and null safety features, enabling writing of concise and safe asynchronous code.",
    "Android Framework Mastery: Developed deep understanding of Activity and Fragment lifecycle, RecyclerView patterns with ViewHolder, the intent system, Content Providers (FileProvider), and runtime permission handling.",
    "Jetpack Libraries: Acquired practical experience with Jetpack Navigation Component (including NavigationUI and BottomNavigationView integration), Room database (entities, DAOs, migrations, Flow observation), and Lifecycle-aware components.",
    "Local Persistence: Learned to design and implement relational database schemas using Room, write DAO queries with reactive Flow return types, and manage database migrations between schema versions.",
    "Image Handling: Gained expertise in image capture and selection workflows, local image storage management, URI handling with FileProvider, and efficient image loading using Coil library with support for both local files and remote URLs.",
    "UI Development: Developed proficiency in Material Design 3 component implementation, custom theming with brand colors, dark theme support, ConstraintLayout layouts, and creating responsive UIs that work across different screen sizes.",
    "Generative AI Tools: Learned to leverage AI assistants for code generation, debugging assistance, documentation writing, and problem-solving, significantly improving development productivity.",
    "Version Control: Gained experience with Git for source code management, including branching strategies, commit practices, and collaborative development workflows."
]
for to in tech_outcomes:
    add_bullet(to)

doc.add_heading('5.2  Design and Product Outcomes', level=2)
design_outcomes = [
    "User-Centered Design: Learned to design interfaces for users with varying technical literacy, resulting in a simple, intuitive UI that minimizes cognitive load.",
    "Material Design 3 Implementation: Applied Material You principles including dynamic color schemes, elevation system, typography scale, and component theming to create a cohesive visual identity.",
    "Brand Identity Development: Created a custom brand color palette inspired by traditional handloom aesthetics, reinforcing the cultural context of the application.",
    "Offline-First Product Thinking: Developed an understanding of designing for environments with limited connectivity, prioritizing local storage and offline functionality.",
    "Accessibility Considerations: Implemented proper contrast ratios, touch target sizes, and descriptive UI labels to ensure the application is accessible to users with varying abilities."
]
for do_d in design_outcomes:
    add_bullet(do_d)

doc.add_heading('5.3  Professional Outcomes', level=2)
prof_outcomes = [
    "Project Management: Learned to scope features realistically, prioritize development tasks, and manage time effectively to deliver a complete, functional application within the internship timeline.",
    "Code Documentation: Developed the habit of writing clear, maintainable code with appropriate documentation, recognizing its importance for long-term project sustainability.",
    "Problem-Solving Methodology: Cultivated a systematic approach to debugging and troubleshooting, learning to isolate issues, test hypotheses, and implement verified fixes.",
    "Communication Skills: Improved ability to articulate technical concepts, discuss architectural decisions, and present project progress through regular stand-up meetings and code reviews.",
    "Self-Directed Learning: Enhanced capacity for independent learning, including reading documentation, exploring open-source codebases, and experimenting with new technologies.",
    "Collaboration: Gained experience working within a development team, understanding the importance of code reviews, consistent coding standards, and effective knowledge sharing."
]
for po in prof_outcomes:
    add_bullet(po)

doc.add_page_break()

# ============================================================
# 6. CONCLUSION
# ============================================================
doc.add_heading('6  Conclusion', level=1)

doc.add_heading('6.1  Summary', level=2)
doc.add_paragraph(
    "The internship at MindMatrix provided a comprehensive learning experience in Android application "
    "development, spanning the complete software development lifecycle from requirement analysis and "
    "architectural design through implementation, testing, and documentation. The Namma Vastra project, "
    "developed as the capstone deliverable, successfully addresses real-world challenges faced by "
    "handloom saree weavers in India through a thoughtfully designed, offline-capable mobile application."
)
doc.add_paragraph(
    "The project demonstrated how modern Android development technologies\u2014including Kotlin, Room "
    "database, Jetpack Navigation, Coil, and Material Design 3\u2014can be combined with generative AI "
    "tools to create production-quality applications efficiently. The application's feature set, "
    "encompassing product cataloging, multi-channel weaver communication, fair price calculation, "
    "trend awareness, and cultural education, provides a holistic solution that addresses the practical, "
    "economic, and cultural dimensions of the handloom ecosystem."
)

doc.add_heading('6.2  What Was Built and Delivered', level=2)
deliverables = [
    "A fully functional Android application (Namma Vastra) with four integrated feature modules: Handloom Gallery, Weaver Contact System, Fair Price Calculator, and Trend Board.",
    "A local-first data architecture using Room database ensuring all core features work without internet connectivity.",
    "An image management system supporting both camera capture and gallery import with internal storage optimization.",
    "A multi-channel communication system integrating phone dialer, SMS, and WhatsApp for weaver connectivity.",
    "A transparent pricing calculator promoting fair trade practices in the handloom industry.",
    "A trend showcase feature with automatic seeding and designer inquiry capabilities.",
    "Complete Material Design 3 theming with custom brand colors and dark mode support.",
    "Comprehensive project documentation and source code with version control."
]
for dl in deliverables:
    add_bullet(dl)

doc.add_heading('6.3  What Makes This Project Stand Out', level=2)
doc.add_paragraph(
    "Namma Vastra distinguishes itself through several key attributes:"
)
standout = [
    "Social Impact: The application directly addresses the needs of an underserved community\u2014traditional handloom weavers\u2014providing digital tools that can improve their economic outcomes and market access.",
    "Cultural Preservation: By educating users about Ilkal sarees and traditional weaving techniques, the app contributes to the preservation of India's rich textile heritage.",
    "Offline-First Architecture: Unlike many modern applications that require constant internet connectivity, Namma Vastra is designed to be fully functional offline, making it accessible to weavers in remote areas.",
    "Practical Simplicity: The application prioritizes simplicity and ease of use, ensuring that weavers with limited technical literacy can effectively utilize its features.",
    "Generative AI Integration: The development process itself demonstrated the effective integration of AI-assisted tools in software development, representing a modern approach to application building."
]
for s in standout:
    add_bullet(s)

doc.add_heading('6.4  Key Takeaways', level=2)
doc.add_paragraph(
    "The internship experience yielded several lasting takeaways:"
)
takeaways = [
    "Technology, when thoughtfully applied, can create meaningful social impact and empower underserved communities.",
    "Modern Android development frameworks, combined with AI-assisted tools, enable rapid development of robust, production-quality applications.",
    "Offline-first architecture is not just a technical constraint but a design philosophy that prioritizes user accessibility and data privacy.",
    "Clean architecture and separation of concerns are essential for building maintainable applications, regardless of project size.",
    "The ability to learn independently and solve problems systematically is as important as technical knowledge in software development.",
    "Generative AI tools are powerful accelerators in the development process, but human judgment and creativity remain irreplaceable for architectural decisions and user experience design."
]
for tk in takeaways:
    add_bullet(tk)

# ============================================================
# SAVE
# ============================================================
output_path = os.path.join(OUTPUT_DIR, "Namma_Vastra_Internship_Report.docx")
doc.save(output_path)
print(f"\nReport saved to: {output_path}")
