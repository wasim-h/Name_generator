import streamlit as st
import namegen as ng

st.title("Baby Name Generator 👶")
st.sidebar.header("Enter Child's Details")

gender = st.sidebar.selectbox("Pick the gender of child",(" "," Boy","Girl"))

ethnicity = st.sidebar.selectbox("Pick the ethnicity",(" ","Indian","Arabian","Chinese","American","English","Japanese"))

if gender.strip() and ethnicity.strip():
    with st.spinner(f"Generating beautiful {ethnicity} {gender} names..."):
        response_dict = ng.name_gen(gender, ethnicity)
        if response_dict and 'text' in response_dict:
                st.header("✨ Here are some names for your little one:")
                
                names_string = response_dict['text'].strip()
                
                names_list = names_string.split(',')
                
                col1, col2 = st.columns(2)
                for i, name in enumerate(names_list):
                    if name.strip(): 
                        if i % 2 == 0:
                            col1.info(f"**{name.strip()}**")
                        else:
                            col2.success(f"**{name.strip()}**")
