import streamlit as st

st.markdown("## Welcome Delaney Carr")
st.markdown("### Click to access your schedule")

if st.button("Open spring 2025 file"):
    png_path = "Delaney_Carr_Schedule.png"  # Ensure the file name is correct and exists in the directory
    
    # Display the PNG in Streamlit - THIS NEEDS TO BE INDENTED
    with open(png_path, "rb") as png_file:
        png_data = png_file.read()
        
        # Display the image
        st.image(png_data, caption="Schedule", use_container_width=True)
        
        # Provide download button
        st.download_button(
            label="Download the schedule",
            data=png_data,
            file_name=png_path,
            mime="image/png"
        )
    st.markdown("### The file has been loaded. You can also download it above.")