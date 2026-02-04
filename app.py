import streamlit as st

#header
st.header("Student Record Management")

#title
st.title("Welcome to Student Management System")
#subheader
st.subheader("Manage student records efficiently")

#horizontal line
st.markdown("--------------")

#text
st.text("This application helps you to manage student records including adding, updating, and deleting student information.")

#write
st.write("enter the student details:")
st.write(123)
st.write([1,2,3])
st.write({"Name": "sravika", "Age": 19, "Course": "AIML"})

#markdown
st.markdown("###this is markdown")
st.markdown("**Bold text**")
st.markdown("*Italic text*")
st.markdown("1. First item\n2. Second item\n3. Third item")

st.markdown("<h3 style='color:blue;'>This is a blue heading</h3>", unsafe_allow_html=True)

#caption
st.caption("This is a caption for student record management system.")

#code method to display code snippets
st.code("""
        def add(a,b):
            return a+b
        """, language='python')

#latex-display mathematical equations
st.latex(r''' a^2 + b^2 = c^2 ''')

#divider-horizontal line separator
st.divider()

#button-clickable button
if st.button("Click Me"):
    st.write("Button clicked!")
    st.success("You have successfully clicked the button.")
    st.balloons()
else:
    st.write("Button not clicked yet.")
    st.error("connection error! please try again later.")

#text input-user will enter text
name = st.text_input("Enter Student Name:")
st.write(f"Hello, {name}!")
if name=="":
    st.warning("name cannot be empty! please enter your name.")
elif not name.isalpha():
    st.error("Invalid name! Please enter alphabets only.")
else:
    st.success("Valid name entered.")

st.divider()

#number input-user will enter number  number_input
#text  text_input
#multiline text   text_area
feedback = st.text_area("Enter your feedback about the student management system:")
st.write("Feedback")

st.divider()

#Checkbox-user can select multiple options
if st.checkbox("I agree to the terms and conditions"):
    st.write("Thank you for agreeing.")

st.divider()

#radio button-user can select one option from multiple options
gender = st.radio("Select your gender:", ("Male", "Female", "Other"))
st.write(f"You selected: {gender}")

st.divider()

#selectbox-dropdown menu
country = st.selectbox("Select your country:", ("USA", "Canada", "UK", "Australia"))
st.write(f"You selected: {country}")

st.divider()

#multiselect-user can select multiple options from a list
skills = st.multiselect("Select your skills:", ["Python", "Java", "C++", "JavaScript"])
st.write(f"You selected: {skills}")

st.divider()

#slider-user can select a value from a range
age = st.slider("Select your age:", 0, 100, 25)
st.write(f"You are {age} years old.")

st.divider()

#file_uploader()-upload files
uploaded_file = st.file_uploader("choose a file:")
if uploaded_file is not None:
    st.write("File uploaded successfully.")
    st.write(f"Filename: {uploaded_file.name}")

st.divider()

#form method to create forms
with st.form("my_form"):
    name = st.text_input("name")
    age = st.number_input("age", 0, 100)
    submit= st.form_submit_button("Submit")

if submit:
    st.write(name, age)

st.divider()

#form_submit_button
with st.form("login"):
    username = st.text_input("username")
    password = st.text_input("password", type="password")
    login= st.form_submit_button("Submit")

if login:
    st.success("Login successful!")

st.divider()
#columns method to create columns
col1, col2, col3 = st.columns(3)
with col1:
    st.header("Column 1")
    st.write("This is column 1")
with col2:
    st.header("Column 2")
    st.write("This is column 2")    
with col3:
    st.header("Column 3")
    st.write("This is column 3")

st.divider()

#container()-group related elements
container = st.container()
container.write("This is inside the container.")
container.button("click")

st.divider()

data = {
    'Name': ['Anurag', 'Sumit', 'Rohit'],
    'Age': [21, 22, 20],
    'Course': ['B.Tech', 'M.Tech', 'BBA']
}
st.table(data)

st.divider()

#sidebar
st.sidebar.title("Menu")
option = st.sidebar.selectbox(
"Choose page",
["Home", "About", "Contact"]
)
st.sidebar.write(f"You selected: {option}")


#info -to print informational message

#cache-to store data
@st.cache_data
def load_data():
    return [1,2,3,4]
data = load_data()
st.write(data)