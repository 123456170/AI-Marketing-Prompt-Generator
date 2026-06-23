import streamlit as st

st.set_page_config(
    page_title="AI Marketing Prompt Generator",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 AI Marketing Prompt Generator")
st.write("Create powerful AI prompts for marketing in seconds.")

menu = st.sidebar.selectbox(
    "Select Tool",
    [
        "Social Media",
        "Email Marketing",
        "Content Strategy",
        "SEO Optimization",
        "Product Launch",
        "Pro Tips"
    ]
)

# SOCIAL MEDIA
if menu == "Social Media":

    st.header("📱 Social Media Prompt")

    platform = st.selectbox(
        "Platform",
        ["LinkedIn", "Twitter", "Instagram", "Facebook"]
    )

    topic = st.text_input(
        "Topic",
        placeholder="AI, Cloud Computing, Cybersecurity"
    )

    audience = st.text_input(
        "Target Audience",
        placeholder="Startup founders, IT managers"
    )

    if st.button("Generate Prompt"):

        prompt = f"""
Create a compelling {platform} post about {topic} for {audience}.

Requirements:
• Engaging and professional tone
• Include 1-2 relevant hashtags
• Keep it concise and actionable
• Include a clear call-to-action
• Make it shareable and thought-provoking

Tone: Professional yet personable
Length: Platform optimized
"""

        st.code(prompt)
        st.download_button(
            "Download Prompt",
            prompt,
            "social_prompt.txt"
        )

# EMAIL
elif menu == "Email Marketing":

    st.header("📧 Email Marketing Prompt")

    email_type = st.selectbox(
        "Email Type",
        [
            "Welcome Email",
            "Promotional Campaign",
            "Newsletter",
            "Follow-up Email",
            "Webinar Invitation"
        ]
    )

    product = st.text_input("Product/Service Name")
    company = st.text_input("Company Name")

    if st.button("Generate Prompt"):

        prompt = f"""
Write a professional {email_type} for {company}.

Product: {product}

Requirements:
• Compelling subject line
• 150-200 words
• Professional but friendly tone
• Clear CTA
• Mobile-friendly formatting
• Avoid spam trigger words
• Personalization where possible

Goal: High open rates and conversions
"""

        st.code(prompt)

# CONTENT STRATEGY
elif menu == "Content Strategy":

    st.header("📊 Content Strategy Prompt")

    industry = st.text_input("Industry")
    audience = st.text_input("Target Audience")
    goal = st.text_input("Marketing Goal")

    if st.button("Generate Prompt"):

        prompt = f"""
Create a 3-month content marketing strategy.

Industry: {industry}
Target Audience: {audience}
Goal: {goal}

Provide:

1. 12 weekly blog topics
2. 4-week social media calendar
3. 3 email campaign ideas
4. 3 webinar/video topics
5. 15 SEO keyword targets
6. KPIs and metrics
7. Distribution channels
8. Budget suggestions
"""

        st.code(prompt)

# SEO
elif menu == "SEO Optimization":

    st.header("🔍 SEO Optimization Prompt")

    product = st.text_input("Product / Service")
    location = st.text_input("Location")

    if st.button("Generate Prompt"):

        prompt = f"""
Generate SEO strategy for:

Product: {product}
Location: {location}

Provide:

1. 20 long-tail keywords
2. 10 short-tail keywords
3. 5 SEO article titles
4. Meta descriptions
5. Internal linking ideas
6. Backlink opportunities
7. Content clusters
8. Competitor keyword analysis

Format as a table.
"""

        st.code(prompt)

# PRODUCT LAUNCH
elif menu == "Product Launch":

    st.header("🚀 Product Launch Prompt")

    product = st.text_input("Product Name")
    description = st.text_area("Product Description")
    target = st.text_input("Target Customers")

    if st.button("Generate Prompt"):

        prompt = f"""
Create a comprehensive product launch plan.

Product: {product}

Description:
{description}

Target Customers:
{target}

Include:

1. Pre-launch campaign
2. Launch day activities
3. Post-launch strategy
4. Press release outline
5. Social media campaigns
6. Email marketing sequence
7. Influencer outreach
8. KPIs and metrics
"""

        st.code(prompt)

# TIPS
elif menu == "Pro Tips":

    st.header("💡 Pro Tips")

    st.markdown("""
### 1. Be Specific
❌ Write marketing content

✅ Write a LinkedIn post (150 words) for startup founders about AI automation.

### 2. Provide Context
Include:
- Audience
- Tone
- Length
- Goal

### 3. Set Requirements
Tell AI exactly what to include.

### 4. Give Examples
Show examples whenever possible.

### 5. Define Success
Mention:
- CTR
- Engagement
- Leads
- Conversions

### Example Prompt

Write an SEO-optimized blog post (800 words) for IT managers about cloud migration cost savings.

Include:
- 3 statistics
- 2 case studies
- CTA
- Internal linking opportunities
- Professional tone
""")