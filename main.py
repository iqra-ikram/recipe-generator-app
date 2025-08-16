import streamlit as st
import requests

# --- Page Config ---
st.set_page_config(page_title="Recipe Search", page_icon="🍲")

# --- Styling ---
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(180deg, #2b5876 0%, #4e4376 100%);
        color: white;
        font-family: 'Segoe UI', sans-serif;
    }
    h1, h2, h3 {
        color: #ffd369;
    }
    .recipe-box {
        background: rgba(255, 255, 255, 0.1);
        padding: 20px;
        border-radius: 15px;
        margin-top: 15px;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.4);
    }
    </style>
""", unsafe_allow_html=True)

# --- Header ---
st.title("🍲 Recipe Search App")
st.subheader("Search any recipe from around the world 🌍")

# --- User Input ---
query = st.text_input("🔍 Enter a dish/ingredient (e.g. chicken, pasta, biryani):")

if st.button("Search Recipe"):
    if query.strip() == "":
        st.warning("⚠️ Please enter a recipe name or ingredient.")
    else:
        url = f"https://www.themealdb.com/api/json/v1/1/search.php?s={query}"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            if data["meals"] is None:
                st.error("❌ No recipes found. Try another search.")
            else:
                for meal in data["meals"]:
                    st.markdown(f"<div class='recipe-box'>", unsafe_allow_html=True)
                    st.header(meal["strMeal"])
                    st.image(meal["strMealThumb"], use_container_width=True)  # ✅ Updated

                    st.subheader("🥗 Ingredients:")
                    for i in range(1, 21):  # 20 ingredients max
                        ingredient = meal.get(f"strIngredient{i}")
                        measure = meal.get(f"strMeasure{i}")
                        if ingredient and ingredient.strip():
                            st.write(f"- {ingredient} ({measure})")

                    st.subheader("👩‍🍳 Instructions:")
                    st.write(meal["strInstructions"])

                    st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.error("⚠️ API request failed. Please try again later.")
