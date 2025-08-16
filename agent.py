import streamlit as st
import random

# --- Page config ---
st.set_page_config(page_title="Recipe Generator", page_icon="🍳")

# --- Styling ---
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(180deg, #3e2f5b 0%, #1c152b 100%);
        color: white;
        font-family: 'Segoe UI', sans-serif;
    }
    h1, h2, h3 {
        color: #ffda77;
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

# --- Recipe Data ---
recipes = [
    {
        "name": "Chicken Biryani",
        "ingredients": ["Chicken", "Rice", "Onion", "Tomato", "Spices"],
        "steps": [
            "Marinate chicken with spices.",
            "Cook rice separately.",
            "Layer rice and chicken, steam for 20 minutes."
        ]
    },
    {
        "name": "Pasta Alfredo",
        "ingredients": ["Pasta", "Cream", "Butter", "Garlic", "Cheese"],
        "steps": [
            "Boil pasta until soft.",
            "Prepare sauce with cream, butter & garlic.",
            "Mix pasta with sauce and top with cheese."
        ]
    },
    {
        "name": "Pakora",
        "ingredients": ["Gram Flour", "Potato", "Onion", "Green Chili", "Spices"],
        "steps": [
            "Make a batter with gram flour & spices.",
            "Dip vegetables in batter.",
            "Deep fry until golden."
        ]
    },
    {
        "name": "French Toast",
        "ingredients": ["Bread", "Eggs", "Milk", "Sugar", "Butter"],
        "steps": [
            "Mix eggs, milk & sugar.",
            "Dip bread slices in mixture.",
            "Fry with butter until golden brown."
        ]
    },
    {
        "name": "Fruit Salad",
        "ingredients": ["Apple", "Banana", "Orange", "Grapes", "Honey"],
        "steps": [
            "Chop all fruits into small pieces.",
            "Mix together in a bowl.",
            "Add honey for sweetness."
        ]
    }
]

# --- Header ---
st.title("🍳 Random Recipe Generator")
st.subheader("Get a delicious recipe instantly!")

# --- Generate Button ---
if st.button("✨ Generate Recipe"):
    recipe = random.choice(recipes)
    
    st.markdown(f"<div class='recipe-box'>", unsafe_allow_html=True)
    st.header(recipe["name"])
    st.subheader("🥗 Ingredients:")
    for ing in recipe["ingredients"]:
        st.write(f"- {ing}")
    
    st.subheader("👩‍🍳 Steps:")
    for i, step in enumerate(recipe["steps"], start=1):
        st.write(f"{i}. {step}")
    st.markdown("</div>", unsafe_allow_html=True)
