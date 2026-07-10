import streamlit as st

st.title("To-Do List")

if "tasks" not in st.session_state:
    st.session_state.tasks = []


def submit():
    new_task = st.session_state.widget.strip()

    if new_task:
        st.session_state.tasks.append({
            "task": new_task,
            "completed": False,
            "notes": "",
            "priority": "Medium",
            "due_date": None
        })

    st.session_state.widget = ""


st.text_input(
    "Add a task",
    key="widget",
    on_change=submit
)

st.write("### Tasks")

if st.session_state.tasks:
    for i, task_item in enumerate(st.session_state.tasks):

        task_item["completed"] = st.checkbox(
            task_item["task"],
            value=task_item["completed"],
            key=f"completed_{i}"
        )

        with st.expander("Add or edit task details"):

            task_item["notes"] = st.text_area(
                "Notes",
                value=task_item["notes"],
                key=f"notes_{i}"
            )

            task_item["priority"] = st.selectbox(
                "Priority",
                options=["Low", "Medium", "High"],
                index=["Low", "Medium", "High"].index(
                    task_item["priority"]
                ),
                key=f"priority_{i}"
            )

            task_item["due_date"] = st.date_input(
                "Due date",
                value=task_item["due_date"],
                key=f"due_date_{i}"
            )

        st.divider()

else:
    st.write("No tasks added")