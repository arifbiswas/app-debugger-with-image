
import streamlit as st


from api_calling import solution_generator


# app site config 
st.set_page_config(
    page_title="App Debugger :sunglasses:",
    page_icon=":computer:",
    layout="wide",
)

#title Part
st.title("Debugger you code :computer:")
st.markdown("Upload an image and get a hint of your code or code with solutions")
st.divider()

#Sidbar
with st.sidebar : 
    st.header("Controller")

    images = st.file_uploader("Upload you images for make summery", type=["png","jpg","jpeg"], max_upload_size=15,accept_multiple_files=True)

    if images : 

        if len(images) > 2 :
            st.error("Upload at max 2 images")

        else :
            st.subheader("Your uploaded images")
            col = st.columns(len(images))
         
            for i,img in enumerate(images) :
                with col[i] :
                    st.image(img)

    # set difecaties with select bos
    selected_option = st.selectbox("Select your difficulty of your quiz",("Hints","Solutions with code"),index=None)

    is_press = st.button("Debug Code",type="primary")

if is_press :
    if not images : 
        st.error("You have must upload a 1 image")

    elif not selected_option : 
        st.error("Must select a option")

    elif images and selected_option : 
        ## Note 
        with st.container(border=True) :
            st.subheader(f"Debug your code and make {selected_option} for solve your problem")

            with st.spinner(f"AI is debug your code give the {selected_option}") : 
                 solution = solution_generator(images,selected_option) 
                 st.markdown(solution)

       