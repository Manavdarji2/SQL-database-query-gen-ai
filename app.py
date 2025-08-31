from langchain_helper import get_few_shot_pompt

import streamlit as st



st.title("AtliQ T shirtsL Database Q&A")


questions=st.text_input("Question: ")


if questions:
    chain=get_few_shot_pompt()
    
    ans=chain.run(questions)
    st.header("Answer:")
    st.write(ans)