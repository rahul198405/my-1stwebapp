import streamlit as st
import functions

todos = functions.get_todos()


def add_todo():
    todo_n = st.session_state["new_todo"] + "\n"
    todos.append(todo_n)
    functions.write_todos(todos)


st.title("TO-Do App")
st.subheader("Task To-Do")
st.write("This app will increase your productivity.")

for index, todo in enumerate(todos):
    ch_box= st.checkbox(todo, key=todo)
    if ch_box:
        todos.pop(index)
        functions.write_todos(todos)
        del st.session_state[todo]
        st.rerun()

st.text_input(label="", placeholder="Enter your task Here..."
              , on_change=add_todo, key="new_todo")


