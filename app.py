import streamlit as st

st.title("📝 To-Do List")

if "tasks" not in st.session_state:
    st.session_state.tasks = []

task = st.text_input("Write a new task:")

if st.button("Add"):
    if task.strip():
        st.session_state.tasks.append(task)
    else:
        st.warning("Please write a task first!")

st.write("**Your tasks:**")

for i, t in enumerate(st.session_state.tasks):
    col1, col2 = st.columns([4, 1])
    done = col1.checkbox(t, key=f"check_{i}")
    if done:
        col1.write("✅ Completed")
    if col2.button("Delete", key=f"delete_{i}"):
        st.session_state.tasks.pop(i)
        st.rerun()