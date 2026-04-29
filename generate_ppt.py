from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

# Create presentation
prs = Presentation()

# Define slide layouts
TITLE_SLIDE_LAYOUT = prs.slide_layouts[0]
BULLET_SLIDE_LAYOUT = prs.slide_layouts[1]

# Common colors
NEON_GREEN = RGBColor(0, 255, 136)
DARK_BG = RGBColor(14, 17, 23)
WHITE = RGBColor(250, 250, 250)

def add_title_slide(prs, title_text, subtitle_text):
    slide = prs.slides.add_slide(TITLE_SLIDE_LAYOUT)
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = DARK_BG
    
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    
    title.text = title_text
    title.text_frame.paragraphs[0].font.color.rgb = NEON_GREEN
    title.text_frame.paragraphs[0].font.name = 'Arial'
    title.text_frame.paragraphs[0].font.bold = True
    
    subtitle.text = subtitle_text
    subtitle.text_frame.paragraphs[0].font.color.rgb = WHITE

def add_bullet_slide(prs, title_text, bullet_points):
    slide = prs.slides.add_slide(BULLET_SLIDE_LAYOUT)
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = DARK_BG
    
    title = slide.shapes.title
    body = slide.placeholders[1]
    
    title.text = title_text
    title.text_frame.paragraphs[0].font.color.rgb = NEON_GREEN
    
    tf = body.text_frame
    tf.text = bullet_points[0]
    tf.paragraphs[0].font.color.rgb = WHITE
    
    for point in bullet_points[1:]:
        p = tf.add_paragraph()
        p.text = point
        p.font.color.rgb = WHITE
        p.level = 0

# Slide 1: Title
add_title_slide(prs, "Burn & Bite 🏋️", "Your AI-Powered Fitness Kitchen Companion\nSoftware Engineering Mini-Project")

# Slide 2: Problem Statement
add_bullet_slide(prs, "Problem Statement", [
    "Fitness enthusiasts struggle to track their precise macro-nutrient requirements.",
    "People often have leftover vegetables in their fridge but don't know what healthy meals to cook.",
    "Existing apps are either pure calorie trackers or generic recipe apps, with no overlap.",
    "The process of calculating TDEE (Total Daily Energy Expenditure) is manual and confusing for beginners."
])

# Slide 3: Our Solution
add_bullet_slide(prs, "The Solution: Burn & Bite", [
    "An integrated web application that combines a recipe engine with a dynamic nutritional calculator.",
    "Users select leftover ingredients from their fridge to find the highest-matching high-protein recipes.",
    "Built-in macro calculator automatically computes BMR and TDEE using the Mifflin-St Jeor equation.",
    "Generates a 'Daily Blueprint' of required Calories, Proteins, Carbs, and Fats based on the user's goals (Bulk, Lean Bulk, Lose Weight)."
])

# Slide 4: Key Features
add_bullet_slide(prs, "Key Features", [
    "User Authentication & Profile Saving: Secure login system storing user goals and metrics.",
    "Dynamic Nutritional Calculator: Real-time math computing macros based on age, height, weight, and activity level.",
    "Smart Ingredient Matching: SQL-powered search ranking recipes by ingredient availability.",
    "Premium Dark Mode UI: Aesthetic 'Gym Freak' design using Streamlit and custom CSS.",
    "Data Visualization: Plotly-powered interactive donut charts for macro breakdowns."
])

# Slide 5: Technology Stack
add_bullet_slide(prs, "Technology Stack", [
    "Frontend Framework: Python using Streamlit (Rapid UI development)",
    "Backend Database: MySQL (Relational Data Storage)",
    "Data Processing: Pandas (Dataframes and metrics)",
    "Data Visualization: Plotly (Interactive charts)",
    "Security: bcrypt (Password hashing)",
    "Styling: Custom CSS and Google Fonts (Outfit)"
])

# Slide 6: Database Architecture
add_bullet_slide(prs, "Database Architecture", [
    "Normalized to 3NF for data integrity and optimized queries.",
    "Users Table: Stores login credentials (Username, Password Hash).",
    "User_Profiles Table: Stores goals, physical metrics, and calculated target macros.",
    "Ingredients Table: Dictionary of all available healthy ingredients.",
    "Recipes Table: Stores recipe details, instructions, and macro values.",
    "Recipe_Mapping Table: Junction table linking Recipes to their required Ingredients."
])

# Slide 7: Software Development Life Cycle (SDLC)
add_bullet_slide(prs, "SDLC Methodology", [
    "1. Requirements Analysis: Defined SRS, identifying gym-goers as the target demographic.",
    "2. Design: Created database ER models and designed the Dark Mode UI/UX flow.",
    "3. Implementation: Developed the Streamlit app and MySQL seed scripts in Python.",
    "4. Testing: Conducted manual black-box testing validating the macro math and database queries.",
    "5. Deployment ready."
])

# Slide 8: Future Enhancements
add_bullet_slide(prs, "Future Enhancements", [
    "API Integration: Linking with grocery delivery services to auto-order missing recipe ingredients.",
    "Barcode Scanning: Allowing users to scan barcodes to instantly add items to their virtual fridge.",
    "Wearable Sync: Integration with Apple Health or Fitbit to automatically adjust TDEE based on daily steps.",
    "AI Recipe Generation: Using LLMs to dynamically create brand new recipes out of selected ingredients."
])

# Save presentation
file_path = "Burn_and_Bite_Presentation.pptx"
prs.save(file_path)
print(f"Presentation saved successfully to {file_path}")
