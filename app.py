import streamlit as st
import requests

# ---------------------------------
# PAGE CONFIG
# ---------------------------------
st.set_page_config(page_title="Face Verification (Face++)", layout="centered")

st.title("🪪 Face Verification System (Face++ API)")
st.write(
    "Upload two images. The system uses Face++ AI "
    "to verify whether both images belong to the same person."
)

# ---------------------------------
# FACE++ API CREDENTIALS (CHANGE ONLY THESE)
# ---------------------------------
API_KEY = "WEDWryxxDiZxCupGYSjdGGAF92ASpUea"
API_SECRET ="q0mBaNFRpb_rq4Sv2dKJKhl1G6h6gMBw"

FACEPP_URL = "https://api-us.faceplusplus.com/facepp/v3/compare"

# ---------------------------------
# IMAGE UPLOAD
# ---------------------------------
img1 = st.file_uploader("Upload Image 1", type=["jpg", "jpeg", "png"])
img2 = st.file_uploader("Upload Image 2", type=["jpg", "jpeg", "png"])

# ---------------------------------
# VERIFICATION LOGIC
# ---------------------------------
if img1 and img2:
    st.image([img1, img2], caption=["Image 1", "Image 2"], width=250)

    if st.button("🔍 Verify Faces"):
        with st.spinner("Face++ AI is analyzing the images..."):
            try:
                files = {
                    "image_file1": img1,
                    "image_file2": img2
                }

                data = {
                    "api_key": API_KEY,
                    "api_secret": API_SECRET
                }

                response = requests.post(FACEPP_URL, data=data, files=files)
                result = response.json()

                if "confidence" not in result:
                    st.error("❌ Face++ could not process the images.")
                    st.code(result)
                else:
                    confidence = result["confidence"]
                    threshold = result["thresholds"]["1e-3"]

                    if confidence > threshold:
                        st.success(
                            f"✅ SAME PERSON\n\nConfidence: {confidence:.2f}"
                        )
                    else:
                        st.error(
                            f"❌ DIFFERENT PERSONS\n\nConfidence: {confidence:.2f}"
                        )

            except Exception as e:
                st.error("⚠️ Verification failed.")
                st.code(str(e))

else:
    st.info("Please upload both images to proceed.")


