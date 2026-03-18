"""
Generate the AI304 Assignment 1 PowerPoint presentation.
Run: python generate_pptx.py
Output: presentation/AI304_Assignment1.pptx
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# ── Constants ──────────────────────────────────────────────────
NAVY = RGBColor(0x0A, 0x1A, 0x3A)       # Dark navy background
WHITE = RGBColor(0xFF, 0xFF, 0xFF)       # White text
GOLD = RGBColor(0xFF, 0xD7, 0x00)        # Gold accent
LIGHT_BLUE = RGBColor(0x4F, 0xC3, 0xF7)  # Light blue accent
LIGHT_GRAY = RGBColor(0xBD, 0xBD, 0xBD)  # Subtle gray
TEAL = RGBColor(0x1A, 0xBC, 0x9C)        # Teal accent
RED = RGBColor(0xE7, 0x4C, 0x3C)         # Red accent
GREEN = RGBColor(0x2E, 0xCC, 0x71)       # Green accent

SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)


def set_slide_bg(slide, color):
    """Set the background colour of a slide."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_textbox(slide, left, top, width, height, text, font_size=18,
                color=WHITE, bold=False, alignment=PP_ALIGN.LEFT,
                font_name='Calibri'):
    """Add a text box to a slide with specified formatting."""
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
    return tf


def add_bullet_list(slide, left, top, width, height, items, font_size=16,
                    color=WHITE, font_name='Calibri'):
    """Add a bulleted list to a slide."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = item
        p.font.size = Pt(font_size)
        p.font.color.rgb = color
        p.font.name = font_name
        p.space_after = Pt(6)
        p.level = 0
    return tf


def add_table(slide, left, top, width, height, data, col_widths=None):
    """Add a table to a slide. data = list of lists (rows), first row = header."""
    rows, cols = len(data), len(data[0])
    table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table

    if col_widths:
        for i, w in enumerate(col_widths):
            table.columns[i].width = w

    for r_idx, row in enumerate(data):
        for c_idx, cell_text in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            cell.text = str(cell_text)
            for paragraph in cell.text_frame.paragraphs:
                paragraph.font.size = Pt(12)
                paragraph.font.name = 'Calibri'
                if r_idx == 0:  # Header row
                    paragraph.font.bold = True
                    paragraph.font.color.rgb = WHITE
                    cell.fill.solid()
                    cell.fill.fore_color.rgb = RGBColor(0x1A, 0x3A, 0x6A)
                else:
                    paragraph.font.color.rgb = RGBColor(0x2C, 0x2C, 0x2C)
                    if r_idx % 2 == 0:
                        cell.fill.solid()
                        cell.fill.fore_color.rgb = RGBColor(0xE8, 0xEA, 0xF0)
                    else:
                        cell.fill.solid()
                        cell.fill.fore_color.rgb = RGBColor(0xF5, 0xF6, 0xFA)
    return table


# ══════════════════════════════════════════════════════════════
#  CREATE PRESENTATION
# ══════════════════════════════════════════════════════════════

prs = Presentation()
prs.slide_width = SLIDE_WIDTH
prs.slide_height = SLIDE_HEIGHT

# ── SLIDE 1: Title Slide ─────────────────────────────────────

slide1 = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
set_slide_bg(slide1, NAVY)

# Decorative top line
shape = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE,
    Inches(0), Inches(0), SLIDE_WIDTH, Inches(0.08))
shape.fill.solid()
shape.fill.fore_color.rgb = GOLD
shape.line.fill.background()

# Course code
add_textbox(slide1, Inches(1), Inches(1.5), Inches(11), Inches(0.6),
            'AI304 — Artificial Intelligence', font_size=20, color=LIGHT_BLUE, bold=False)

# Title
add_textbox(slide1, Inches(1), Inches(2.2), Inches(11), Inches(1.2),
            'Consumer Purchase Behaviour\nPattern Discovery', font_size=44, color=WHITE, bold=True)

# Subtitle
add_textbox(slide1, Inches(1), Inches(4.0), Inches(11), Inches(0.5),
            'Assignment 1 — Unsupervised Learning for Retail Analytics',
            font_size=22, color=GOLD, bold=False)

# Student info
add_textbox(slide1, Inches(1), Inches(5.2), Inches(5), Inches(1.0),
            'Student: [Your Name]\nRoll Number: [Your Roll Number]',
            font_size=16, color=LIGHT_GRAY)

# Date
add_textbox(slide1, Inches(7), Inches(5.2), Inches(5), Inches(0.5),
            'Spring 2026', font_size=16, color=LIGHT_GRAY, alignment=PP_ALIGN.RIGHT)

# Bottom decorative line
shape = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE,
    Inches(0), Inches(7.42), SLIDE_WIDTH, Inches(0.08))
shape.fill.solid()
shape.fill.fore_color.rgb = GOLD
shape.line.fill.background()


# ── SLIDE 2: Introduction & Applications ─────────────────────

slide2 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide2, NAVY)

add_textbox(slide2, Inches(0.8), Inches(0.4), Inches(11), Inches(0.7),
            'Introduction & Applications', font_size=36, color=WHITE, bold=True)

# Accent line under title
shape = slide2.shapes.add_shape(MSO_SHAPE.RECTANGLE,
    Inches(0.8), Inches(1.15), Inches(3), Inches(0.05))
shape.fill.solid()
shape.fill.fore_color.rgb = GOLD
shape.line.fill.background()

# What is it?
add_textbox(slide2, Inches(0.8), Inches(1.5), Inches(5.5), Inches(0.5),
            'What is Consumer Behaviour Analysis?', font_size=22, color=GOLD, bold=True)

add_textbox(slide2, Inches(0.8), Inches(2.1), Inches(5.5), Inches(2.0),
            'The systematic study of how customers make purchasing decisions — '
            'what they buy, when they buy it, how often, and how much they spend. '
            'By applying unsupervised machine learning, we discover hidden patterns '
            'and natural customer segments without prior labelling.',
            font_size=15, color=WHITE)

# Real-world applications
add_textbox(slide2, Inches(0.8), Inches(4.0), Inches(5.5), Inches(0.5),
            'Real-World Applications', font_size=22, color=GOLD, bold=True)

apps = [
    ['Application Area', 'Benefit'],
    ['Retail Personalisation', 'Tailored product recommendations'],
    ['Inventory Optimisation', 'Stock what customers actually want'],
    ['Targeted Marketing', 'Right message to right customer segment'],
    ['Loyalty Programs', 'Reward tiers based on purchase behaviour'],
    ['Demand Forecasting', 'Predict seasonal purchase spikes'],
    ['Cross-selling', '"Frequently bought together" bundles']
]
add_table(slide2, Inches(0.8), Inches(4.6), Inches(5.5), Inches(2.5), apps, [Inches(2.0), Inches(3.5)])

# Right side — Methods used box
shape = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
    Inches(7), Inches(1.5), Inches(5.5), Inches(5.5))
shape.fill.solid()
shape.fill.fore_color.rgb = RGBColor(0x12, 0x2A, 0x50)
shape.line.color.rgb = GOLD
shape.line.width = Pt(1.5)

add_textbox(slide2, Inches(7.3), Inches(1.8), Inches(5), Inches(0.5),
            'Methods Used', font_size=22, color=TEAL, bold=True)

methods = [
    '▸ RFM Feature Engineering',
    '   Recency · Frequency · Monetary',
    '',
    '▸ K-Means Clustering',
    '   Customer segmentation into',
    '   actionable behavioural groups',
    '',
    '▸ Apriori Association Mining',
    '   Discover product co-purchase',
    '   patterns for recommendations',
    '',
    '▸ Validation Metrics',
    '   Silhouette · Davies-Bouldin · Lift'
]
add_bullet_list(slide2, Inches(7.3), Inches(2.5), Inches(5), Inches(4.0),
                methods, font_size=13, color=WHITE)


# ── SLIDE 3: Dataset Description ─────────────────────────────

slide3 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide3, NAVY)

add_textbox(slide3, Inches(0.8), Inches(0.4), Inches(11), Inches(0.7),
            'Dataset Description', font_size=36, color=WHITE, bold=True)

shape = slide3.shapes.add_shape(MSO_SHAPE.RECTANGLE,
    Inches(0.8), Inches(1.15), Inches(3), Inches(0.05))
shape.fill.solid()
shape.fill.fore_color.rgb = GOLD
shape.line.fill.background()

# Key stats
add_textbox(slide3, Inches(0.8), Inches(1.5), Inches(5.5), Inches(0.5),
            'UCI Online Retail Dataset', font_size=24, color=GOLD, bold=True)

stats = [
    ['Metric', 'Value'],
    ['Transaction records', '541,909'],
    ['Columns', '8 (InvoiceNo, StockCode, etc.)'],
    ['Period', 'Dec 2010 \u2013 Dec 2011'],
    ['Countries', '38 (primarily UK)'],
    ['Unique customers', '4,372 (after cleaning)'],
    ['Unique products', '~3,900']
]
add_table(slide3, Inches(0.8), Inches(2.2), Inches(5.5), Inches(2.5), stats, [Inches(2.5), Inches(3.0)])

# Sample data table
sample_data = [
    ['InvoiceNo', 'StockCode', 'Description', 'Qty', 'Price', 'CustomerID'],
    ['536365', '85123A', 'CREAM HANGING HEART T-LIGHT HOLDER', '6', '2.55', '17850'],
    ['536365', '71053', 'WHITE METAL LANTERN', '6', '3.39', '17850'],
    ['536365', '84406B', 'CREAM CUPID HEARTS COAT HANGER', '8', '2.75', '17850'],
    ['536366', '22633', 'HAND WARMER UNION JACK', '6', '1.85', '13047'],
    ['536367', '84879', 'ASSORTED COLOUR BIRD ORNAMENT', '32', '1.69', '13047'],
]
add_table(slide3, Inches(0.8), Inches(5.0), Inches(11.5), Inches(2.0), sample_data)

# Right side — data quality box
shape = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
    Inches(7), Inches(1.5), Inches(5.5), Inches(3.0))
shape.fill.solid()
shape.fill.fore_color.rgb = RGBColor(0x12, 0x2A, 0x50)
shape.line.color.rgb = TEAL
shape.line.width = Pt(1.5)

add_textbox(slide3, Inches(7.3), Inches(1.7), Inches(5), Inches(0.5),
            'Data Cleaning Pipeline', font_size=20, color=TEAL, bold=True)

cleaning = [
    ['Step', 'Action Taken'],
    ['Missing Values', 'Removed null CustomerIDs (~25%)'],
    ['Valid Transactions', 'Removed cancelled invoices (prefix C)'],
    ['Outliers', 'Removed negative/zero quantities & prices'],
    ['Redundancy', 'Removed duplicate rows'],
    ['Feature Creation', 'Added TotalPrice = Qty × UnitPrice'],
    ['Scope', 'Filtered to UK transactions only']
]
add_table(slide3, Inches(7.3), Inches(2.3), Inches(5), Inches(2.5), cleaning, [Inches(1.5), Inches(3.5)])


# ── SLIDE 4: Model Architecture & Working ────────────────────

slide4 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide4, NAVY)

add_textbox(slide4, Inches(0.8), Inches(0.4), Inches(11), Inches(0.7),
            'Model Architecture & Working', font_size=36, color=WHITE, bold=True)

shape = slide4.shapes.add_shape(MSO_SHAPE.RECTANGLE,
    Inches(0.8), Inches(1.15), Inches(3), Inches(0.05))
shape.fill.solid()
shape.fill.fore_color.rgb = GOLD
shape.line.fill.background()

# Three-part pipeline boxes
box_width = Inches(3.5)
box_height = Inches(4.5)
box_y = Inches(1.8)
box_colors = [LIGHT_BLUE, GOLD, TEAL]
box_titles = ['1. RFM Feature Engineering', '2. Unsupervised Models', '3. Business Insights']

box_contents = [
    [
        'Aggregate per customer:',
        '',
        'Recency = days since',
        '  last purchase',
        'Frequency = number of',
        '  unique invoices',
        'Monetary = total spend',
        '',
        'Log-transform skewed features',
        'StandardScaler normalisation',
        'Additional: basket size,',
        '  unique products, buy hour'
    ],
    [
        'K-Means Clustering:',
        '• Elbow method for optimal k',
        '• Silhouette score validation',
        '• Assign customer segments',
        '',
        'Apriori Mining:',
        '• Build binary basket matrix',
        '• Find frequent itemsets',
        '• Generate association rules',
        '• Filter: confidence ≥ 50%,',
        '  lift ≥ 1.2',
    ],
    [
        'Cluster Personas:',
        '• Champions / VIP',
        '• New / Promising',
        '• At-Risk / Hibernating',
        '• Lost / Inactive',
        '',
        'Product Recommendations:',
        '• \"Bought Together\" bundles',
        '• Cross-sell suggestions',
        '',
        'Strategic Actions:',
        '• Win-back campaigns',
        '• Upsell & loyalty programs'
    ]
]

for i in range(3):
    x = Inches(0.8 + i * 4.1)

    # Box background
    box = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
        x, box_y, box_width, box_height)
    box.fill.solid()
    box.fill.fore_color.rgb = RGBColor(0x12, 0x2A, 0x50)
    box.line.color.rgb = box_colors[i]
    box.line.width = Pt(2)

    # Box title
    add_textbox(slide4, x + Inches(0.2), box_y + Inches(0.15), box_width - Inches(0.4), Inches(0.5),
                box_titles[i], font_size=17, color=box_colors[i], bold=True, alignment=PP_ALIGN.CENTER)

    # Box content
    add_bullet_list(slide4, x + Inches(0.2), box_y + Inches(0.7),
                    box_width - Inches(0.4), box_height - Inches(0.8),
                    box_contents[i], font_size=12, color=WHITE)

    # Arrow between boxes
    if i < 2:
        arrow_x = x + box_width + Inches(0.1)
        arrow = slide4.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW,
            arrow_x, Inches(3.8), Inches(0.5), Inches(0.4))
        arrow.fill.solid()
        arrow.fill.fore_color.rgb = GOLD
        arrow.line.fill.background()


# ── SLIDE 5: Results & Interpretation ────────────────────────

slide5 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide5, NAVY)

add_textbox(slide5, Inches(0.8), Inches(0.4), Inches(11), Inches(0.7),
            'Results & Interpretation', font_size=36, color=WHITE, bold=True)

shape = slide5.shapes.add_shape(MSO_SHAPE.RECTANGLE,
    Inches(0.8), Inches(1.15), Inches(3), Inches(0.05))
shape.fill.solid()
shape.fill.fore_color.rgb = GOLD
shape.line.fill.background()

# Left: Cluster results
add_textbox(slide5, Inches(0.8), Inches(1.5), Inches(5.5), Inches(0.5),
            'Customer Segments Discovered', font_size=22, color=GOLD, bold=True)

cluster_table = [
    ['Cluster', 'Business Name', 'Key Trait', 'Strategy'],
    ['0', 'Champions / VIP', 'Low R, High F, High M', 'Retain & reward'],
    ['1', 'New / Promising', 'Low R, Low F, Low M', 'Onboard & grow'],
    ['2', 'At-Risk', 'High R, Med F, Med M', 'Win-back campaign'],
    ['3', 'Lost / Inactive', 'High R, Low F, Low M', 'Deprioritise'],
]
add_table(slide5, Inches(0.8), Inches(2.2), Inches(6), Inches(2.0), cluster_table)

# Validation metrics box
shape = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
    Inches(0.8), Inches(4.5), Inches(6), Inches(2.5))
shape.fill.solid()
shape.fill.fore_color.rgb = RGBColor(0x12, 0x2A, 0x50)
shape.line.color.rgb = TEAL
shape.line.width = Pt(1.5)

add_textbox(slide5, Inches(1.0), Inches(4.7), Inches(5.5), Inches(0.4),
            'Validation Metrics', font_size=18, color=TEAL, bold=True)

validation = [
    ['Metric', 'Purpose'],
    ['Silhouette Score', 'Evaluated for k=2 to 10'],
    ['Davies-Bouldin', 'Lower index = better separated clusters'],
    ['Elbow Method', 'Optimal k detection via kneed library']
]
add_table(slide5, Inches(1.0), Inches(5.2), Inches(5.5), Inches(1.5), validation, [Inches(1.8), Inches(3.7)])

# Right: Top 5 Association Rules table
add_textbox(slide5, Inches(7.2), Inches(1.5), Inches(5.5), Inches(0.5),
            'Top 5 Association Rules', font_size=22, color=GOLD, bold=True)

rules_table = [
    ['If Customer Buys...', 'Recommend...', 'Lift'],
    ['Item A', 'Item B', '> 3.0'],
    ['Item C', 'Item D', '> 2.5'],
    ['Item E', 'Item F', '> 2.0'],
    ['Item G, Item H', 'Item I', '> 1.8'],
    ['Item J', 'Item K', '> 1.5'],
]
add_table(slide5, Inches(7.2), Inches(2.2), Inches(5.3), Inches(2.0), rules_table)

add_textbox(slide5, Inches(7.2), Inches(4.4), Inches(5.5), Inches(1.0),
            '* Actual product names and lift values will populate\n'
            '  when notebooks are executed with the real dataset.\n'
            '  See Notebook 03 for the full rule table.',
            font_size=12, color=LIGHT_GRAY)


# ── SLIDE 6: Ethical & Societal Benefits + Demo Note ─────────

slide6 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide6, NAVY)

add_textbox(slide6, Inches(0.8), Inches(0.4), Inches(11), Inches(0.7),
            'Ethical Considerations & Societal Benefits', font_size=36, color=WHITE, bold=True)

shape = slide6.shapes.add_shape(MSO_SHAPE.RECTANGLE,
    Inches(0.8), Inches(1.15), Inches(3), Inches(0.05))
shape.fill.solid()
shape.fill.fore_color.rgb = GOLD
shape.line.fill.background()

# Left: Ethics
add_textbox(slide6, Inches(0.8), Inches(1.5), Inches(5.5), Inches(0.5),
            'Ethical Considerations', font_size=22, color=RED, bold=True)

ethics = [
    ['Area', 'Consideration'],
    ['Privacy', 'Customer IDs are anonymised; requires data minimisation'],
    ['Fairness', 'RFM is behaviour-based, but must audit for socioeconomic bias'],
    ['Transparency', 'Association rules are inherently explainable'],
    ['Limitations', 'No ground truth; cluster labels are subjective']
]
add_table(slide6, Inches(0.8), Inches(2.1), Inches(5.5), Inches(3.5), ethics, [Inches(1.5), Inches(4.0)])

# Right: Societal Benefits
add_textbox(slide6, Inches(7.2), Inches(1.5), Inches(5.5), Inches(0.5),
            'Societal Benefits', font_size=22, color=GREEN, bold=True)

benefits = [
    ['Benefit', 'Impact'],
    ['Reduced Waste', 'Better inventory planning cuts overproduction'],
    ['Personalisation', 'Customers receive relevant recommendations'],
    ['Small Business', 'Accessible analytics level the playing field'],
    ['Efficiency', 'Optimised supply chains reduce costs']
]
add_table(slide6, Inches(7.2), Inches(2.1), Inches(5.5), Inches(3.5), benefits, [Inches(1.5), Inches(4.0)])

# Demo note at bottom
shape = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
    Inches(2), Inches(6.0), Inches(9.3), Inches(1.0))
shape.fill.solid()
shape.fill.fore_color.rgb = RGBColor(0x12, 0x2A, 0x50)
shape.line.color.rgb = GOLD
shape.line.width = Pt(2)

add_textbox(slide6, Inches(2.3), Inches(6.15), Inches(8.7), Inches(0.7),
            'Full Demo: Run Notebook 04 — visualization cells produce all charts shown above.\n'
            'Execute notebooks 01 -> 05 sequentially for the complete analysis pipeline.',
            font_size=15, color=GOLD, bold=True, alignment=PP_ALIGN.CENTER)


# ── SAVE ──────────────────────────────────────────────────────

output_path = 'presentation/AI304_Assignment1.pptx'
prs.save(output_path)
print(f'Presentation saved to: {output_path}')
print(f'Total slides: {len(prs.slides)}')
