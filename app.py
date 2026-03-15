
import streamlit as st

st.title("Enterprise Context-Aware AI Assistant")

st.write("This prototype detects ambiguous enterprise terms and asks for clarification.")

ambiguous_terms = {
    "apple": ["Fruit inventory", "Product brand", "Premium dessert category", "Internal project code"],
    "issue": ["Support ticket", "Book issue", "Problem report"],
    "line": ["Production line", "Communication line"]
}

query = st.text_input("Enter your query")

if query:
    found = None
    for word in ambiguous_terms:
        if word in query.lower():
            found = word
            break

    if found:
        st.write(f"The word '{found}' may have multiple meanings.")
        choice = st.selectbox("Please clarify:", ambiguous_terms[found])
        st.success(f"Interpreting '{found}' as: {choice}")
    else:
        st.success("No ambiguity detected. Processing query...")
