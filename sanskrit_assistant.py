import streamlit as st

st.set_page_config(page_title="Sanskrit AI Assistant")

st.title("संस्कृत AI Assistant")
st.subheader("Explore Sanskrit roots and meanings")

st.write("Enter a Sanskrit root: भू, गम् or पठ्")

records = [
    {
        "root": "गम्",
        "meaning": "गत्याम्",
        "english": "To go, to move, or to proceed from one place to another.",
        "telugu": "వెళ్ళుట; ఒక ప్రదేశం నుండి మరొక ప్రదేశానికి కదలుట.",
        "gana": "भ्वादिगण",
        "pada": "परस्मैपदी",
        "classification": "सकर्मक, अनिट्",
        "page": "2-306-b",
        "record_id": 10610
    },
    {
        "root": "पठ्",
        "meaning": "वाचि",
        "english": "To read, recite, or study aloud.",
        "telugu": "చదవడం; పఠించడం; శ్లోకాన్ని ఉచ్చరించడం.",
        "gana": "भ्वादिगण",
        "pada": "परस्मैपदी",
        "classification": "सकर्मक, सेट्",
        "page": "3-019-c",
        "record_id": 20040
    },
    {
        "root": "भू",
        "meaning": "सत्तायाम्",
        "english": "To be, to exist, or to come into existence.",
        "telugu": "ఉండుట; ఉనికిలో ఉండుట; ఉనికిలోనికి రావడం.",
        "gana": "भ्वादिगण",
        "pada": "परस्मैपदी",
        "classification": "अकर्मक, सेट्",
        "page": "3-521-b",
        "record_id": 25174
    },
    {
        "root": "भू",
        "meaning": "शुद्धिचिन्तयोः, मिश्रणे",
        "english": "The source associates this entry with purification, reflection and mixing. Further interpretation is needed.",
        "telugu": "ఈ నమోదు శుద్ధి, చింతన మరియు మిశ్రమం అనే భావాలతో సంబంధం కలిగి ఉంది. మరింత పరిశీలన అవసరం.",
        "gana": "चुरादिगण",
        "pada": "परस्मैपदी",
        "classification": "सकर्मक, सेट्",
        "page": "3-521-b",
        "record_id": 25175
    }
]
# Sanskrit word forms and their roots

word_forms = {
    "भवति": "भू",
    "अभवत्": "भू",
    "भविष्यति": "भू"
}
word = st.text_input("Enter a Sanskrit word:")

if st.button("Search"):
    search_word = word.strip()
    search_word = word_forms.get(search_word, search_word)
    search_word = search_word.rstrip("्")

    matches = [
        record for record in records
        if record["root"].rstrip("्") == search_word
    ]

    if matches:
        st.success("Dictionary records found!")

        for record in matches:
            st.header(record["root"])

            st.write("Original Sanskrit meaning:",
                     record["meaning"])

            st.markdown("**English explanation**")
            st.write(record["english"])

            st.markdown("**తెలుగు వివరణ**")
            st.write(record["telugu"])

            st.divider()

            st.write("Gana:", record["gana"])
            st.write("Pada:", record["pada"])
            st.write("Classification:", record["classification"])
            st.write("Printed page:", record["page"])
            st.write("Record ID:", record["record_id"])

            st.divider()

    else:
        st.warning("No record found in our current sample dictionary.")
