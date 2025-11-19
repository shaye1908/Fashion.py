import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Designer Fashion Trends", layout="wide")

st.title("✨ Designer Fashion Trends 2025-2026")
st.markdown("Explore the hottest trends from the runways shaping the future of fashion")

# Sidebar navigation
with st.sidebar:
    st.header("Navigation")
    page = st.radio("Select a Section:", 
                    ["Overview", "Key Trends", "Color Palette", "Trend Forecast", "Designer Spotlight"])

# Data structures
trends_data = {
    "Trend": [
        "Asymmetric Design",
        "Strapless Dresses",
        "Loud Luxury",
        "Preppy Aesthetic",
        "Sheer Details",
        "Fringe Details",
        "Oversized Outerwear",
        "Animal Prints",
        "Power Dressing 2.0",
        "Maximalist Style"
    ],
    "Season": ["Spring 2025", "Spring 2025", "2025-2026", "Spring 2026", "2026", "2026", "Winter 2025", "Winter 2025", "Spring 2026", "2025-2026"],
    "Growth %": [10, 15, 200, 200, 15, 12, 18, 20, 25, 30],
    "Description": [
        "One-shoulder tops, one-leg pants, asymmetric necklines",
        "Modern take on classic silhouette with bold textures",
        "Bold colors and statement pieces replace quiet luxury",
        "Heritage-inspired style with modern twist",
        "Sexy yet delicate transparency in layers",
        "Elegant fringe on dresses, bags, and accessories",
        "Maxi coats, wraps, and roomy faux leather jackets",
        "Leopard, zebra, snakeskin, cow prints",
        "Exaggerated shoulders, feminine power",
        "Bold patterns, textures, and vibrant colors"
    ],
    "Key Designers": [
        "MM6 Maison Margiela, Acne Studios",
        "LaQuan Smith, Alaïa",
        "Miu Miu, Fendi",
        "Prada, Boss, Missoni",
        "See-through fabrics across silhouettes",
        "Resort 2026 collections",
        "Luxury & streetwear brands",
        "Multiple heritage houses",
        "Versace, MCQ",
        "Prabal Gurung"
    ]
}

colors_data = {
    "Color": ["Bright Primary Colors", "Jewel Tones", "Butter Yellow", "Leopard Neutrals", "Polka Dots"],
    "Season": ["Spring 2026", "Spring 2026", "2026", "2025-2026", "Winter 2025"],
    "Vibe": ["Bold & Energetic", "Rich & Sophisticated", "Warm & Playful", "Classic & Timeless", "Retro & Fun"]
}

# Page content
if page == "Overview":
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Major Shift", "Loud Luxury", "From Quiet Luxury")
    with col2:
        st.metric("Preppy Trend Growth", "+200%", "Search surge in 2025")
    with col3:
        st.metric("Top Design Focus", "Bold Expression", "Self & Individuality")
    
    st.markdown("---")
    st.subheader("🎨 The Fashion Evolution")
    st.markdown("""
    The fashion landscape is undergoing a dramatic transformation. After years of minimalism and "quiet luxury," 
    the industry is embracing **maximalism, bold colors, and self-expression**.
    
    **Key Shifts:**
    - 🌈 From neutral tones to vibrant, pigmented colors
    - ✨ From understated elegance to statement-making pieces
    - 👗 From minimalism to texture, patterns, and personality
    - 💪 Power dressing evolves with feminine elements
    """)
    
    st.subheader("📊 What's Driving These Changes")
    st.markdown("""
    - **Economic Mood:** Fashion reflects society's confidence and optimism
    - **Gen Z Influence:** Younger consumers demand authentic self-expression
    - **Social Media:** Micro-trends fuel faster cycle changes
    - **Inclusivity:** Gender-neutral and diverse fashion gaining momentum
    """)

elif page == "Key Trends":
    st.subheader("🔥 Top 10 Emerging Trends")
    
    df = pd.DataFrame(trends_data)
    
    # Trend filter
    selected_season = st.multiselect("Filter by Season:", df["Season"].unique(), default=df["Season"].unique())
    filtered_df = df[df["Season"].isin(selected_season)]
    
    # Sort by growth
    filtered_df = filtered_df.sort_values("Growth %", ascending=False)
    
    for idx, row in filtered_df.iterrows():
        with st.expander(f"**{row['Trend']}** ({row['Season']})"):
            col1, col2 = st.columns([2, 1])
            with col1:
                st.markdown(f"**Description:** {row['Description']}")
                st.markdown(f"**Key Designers:** {row['Key Designers']}")
            with col2:
                st.metric("Growth Potential", f"+{row['Growth %']}%")

elif page == "Color Palette":
    st.subheader("🎨 2025-2026 Color Trends")
    
    df_colors = pd.DataFrame(colors_data)
    
    colors_hex = {
        "Bright Primary Colors": "#FF0000",
        "Jewel Tones": "#2E7D32",
        "Butter Yellow": "#FFD700",
        "Leopard Neutrals": "#8B4513",
        "Polka Dots": "#FFB6C1"
    }
    
    for idx, row in df_colors.iterrows():
        col1, col2, col3 = st.columns([0.5, 2, 1])
        with col1:
            st.markdown(f"""
            <div style="width: 50px; height: 50px; background-color: {colors_hex.get(row['Color'], '#CCCCCC')}; 
            border-radius: 5px; border: 2px solid #ddd;"></div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown(f"**{row['Color']}**  \n*{row['Vibe']}*")
        with col3:
            st.write(f"Season: {row['Season']}")

elif page == "Trend Forecast":
    st.subheader("📈 Trend Forecast Timeline")
    
    forecast = {
        "Now (Late 2025)": [
            "✓ Oversized outerwear dominates",
            "✓ Animal prints (leopard, zebra, snakeskin)",
            "✓ Bold jewelry & statement accessories",
            "✓ Fringe & texture play"
        ],
        "Early 2026": [
            "🔮 Preppy aesthetic peak",
            "🔮 Asymmetric designs everywhere",
            "🔮 Bright primary color explosion",
            "🔮 Feminine power dressing"
        ],
        "Mid-Late 2026": [
            "🌟 Sheer + Romance balance mastered",
            "🌟 Maximalism fully embraced",
            "🌟 Personalized & customized pieces",
            "🌟 Gender-neutral fashion normalized"
        ]
    }
    
    for period, items in forecast.items():
        with st.expander(period, expanded=period=="Now (Late 2025)"):
            for item in items:
                st.markdown(item)

elif page == "Designer Spotlight":
    st.subheader("👗 Leading Designers to Watch")
    
    designers = {
        "Prabal Gurung": {
            "specialty": "Maximalism Master",
            "known_for": "Bold color stories, voluminous gowns, sculptural detailing",
            "aesthetic": "Energetic, emotional, structured yet soft"
        },
        "Miu Miu": {
            "specialty": "Loud Luxury Pioneer",
            "known_for": "Cone bras, power dressing with feminine twist",
            "aesthetic": "Daring, provocative, empowering"
        },
        "Prada": {
            "specialty": "Trend Setter",
            "known_for": "Preppy reinvention, bold prints, house codes",
            "aesthetic": "Modern, sophisticated, innovative"
        },
        "Fendi": {
            "specialty": "Luxury Elegance",
            "known_for": "Nonna-coded fur coats, lace trims, Milanese style",
            "aesthetic": "Refined, timeless, luxurious"
        }
    }
    
    for designer, info in designers.items():
        col1, col2 = st.columns([1, 2])
        with col1:
            st.subheader(designer)
        with col2:
            st.markdown(f"*{info['specialty']}*")
        
        st.markdown(f"""
        **Known For:** {info['known_for']}  
        **Aesthetic:** {info['aesthetic']}
        """)
        st.divider()

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #888; font-size: 12px;'>
    Last Updated: November 2025 | Data sourced from major fashion publications & runway shows
</div>
""", unsafe_allow_html=True)
