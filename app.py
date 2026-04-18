import streamlit as st
from PIL import Image
import io
import requests
import google.generativeai as genai

GEMINI_API_KEY = "Your_API_Key"  # Replace with your actual key

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

# Function 1: Enhance prompt using Gemini (Text-to-Text)
def enhance_prompt_with_gemini(user_input):
    """Use Gemini to create a detailed car design brief."""
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    response = model.generate_content(f"""
    You are a senior automotive design expert. Convert this rough car idea into a detailed, 
    vivid prompt for an AI image generator.
    
    Include: car type, color/materials, lighting, environment, camera angle, mood.
    
    User idea: {user_input}
    
    Output ONLY the enhanced prompt (2-3 sentences):
    """)
    
    return response.text

# Function 2: Generate image using a FREE image API (no credit card needed)
def generate_car_image_free(prompt):
    """Use Pollinations.ai - completely free image generation API"""
    
    # Pollinations.ai offers free Flux image generation
    # They have a generous free tier with no rate limits
    url = f"https://image.pollinations.ai/prompt/{requests.utils.quote(prompt)}"
    
    # Add parameters for better car images
    params = {
        "width": 1024,
        "height": 768,
        "nologo": "true",
        "model": "flux"  # Using Flux model
    }
    
    try:
        response = requests.get(url, params=params, timeout=30)
        if response.status_code == 200:
            img = Image.open(io.BytesIO(response.content))
            return img
        else:
            st.error(f"Image API error: {response.status_code}")
            return None
    except Exception as e:
        st.error(f"Error generating image: {str(e)}")
        return None

# Streamlit UI
st.set_page_config(page_title="AutoVision Studio", layout="wide")
st.title("🚗 Automotive Concept Visualizer (Completely Free)")
st.caption("Powered by Google Gemini + Pollinations.ai - No credit card required!")

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Your Vision")
    user_prompt = st.text_area(
        "Describe your dream vehicle:", 
        "A sleek hydrogen-powered hypercar, matte black with gold rims, rainy Tokyo street at night",
        height=150
    )
    
    if st.button("🎨 Generate Concept", type="primary"):
        if user_prompt:
            with st.spinner("🧠 Enhancing your design with Gemini AI..."):
                enhanced = enhance_prompt_with_gemini(user_prompt)
                st.session_state['enhanced'] = enhanced
            
            with st.spinner("🎨 Rendering your car (10-15 seconds)..."):
                img = generate_car_image_free(enhanced)
                if img:
                    st.session_state['img'] = img
                    st.session_state['success'] = True
                else:
                    st.session_state['success'] = False

with col2:
    st.subheader("2. Generated Output")
    if 'img' in st.session_state and st.session_state.get('success'):
        st.image(st.session_state['img'], use_container_width=True)
        
        # Download button
        if st.button("💾 Save as PNG"):
            st.session_state['img'].save("car_design.png")
            st.success("Saved as 'car_design.png'")
        
        with st.expander("📝 View AI Design Narrative", expanded=True):
            if 'enhanced' in st.session_state:
                st.write(st.session_state['enhanced'])
    else:
        st.info("✨ Your car design will appear here!")
        st.caption("Try examples like:\n• Red Ferrari on coastal highway\n• Futuristic electric SUV in cyberpunk city\n• Vintage Mustang in desert")

# Sidebar info
with st.sidebar:
    st.markdown("### 🎯 Tips")
    st.markdown("""
    **Best prompts include:**
    - Color and finish (matte black, pearl white)
    - Environment (city, desert, racetrack)
    - Lighting (sunset, neon, studio)
    - Camera angle (wide shot, close-up)
    
    **Examples:**
    - "Blue Tesla driving through mountains at sunset"
    - "Gold Lamborghini in front of luxury hotel"
    - "Rusty off-road jeep in muddy jungle"
    """)
    
    st.markdown("---")
    st.markdown("### 👥 Team Members")
    st.markdown("""
    1. Mohit Chauhan (EN22CS301605)
    2. Mohit Kumar Gupta (EN22CS301607)
    3. Mouli Shukla (EN22CS301615)
    4. Naman Nayak (EN22CS301630)
    5. Nikhil Javery (EN22CS301647)
    """)
    
    st.markdown("---")
    st.markdown("### 📊 Tech Stack")
    st.markdown("""
    ✅ Google Gemini 1.5 Flash (Free)
    ✅ Pollinations.ai Flux (Free)
    ✅ No credit card required
    """)